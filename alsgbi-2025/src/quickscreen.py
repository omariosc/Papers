#!/usr/bin/env python3
"""
Quick and efficient screening for large batches
"""

import subprocess
import json
import csv
import re
import logging
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional, Tuple
import sys
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    datefmt='%H:%M:%S'
)
logger = logging.getLogger(__name__)


class QuickScreener:
    """Fast screening with timeout handling"""
    
    def __init__(self, timeout: int = 10):
        self.timeout = timeout
        self.claude_path = Path("/Users/scsoc/.claude/local/claude")
        self.stats = {
            'total': 0,
            'included': 0,
            'excluded': 0,
            'timeouts': 0,
            'tags': {}
        }
    
    def parse_ris_file(self, file_path: Path) -> List[Dict]:
        """Parse RIS file into entries"""
        entries = []
        current_entry = {}
        current_field = None
        
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.rstrip('\n\r')
                
                if len(line) >= 6 and line[2:6] == '  - ':
                    field_tag = line[:2].strip()
                    field_content = line[6:]
                    
                    if field_tag == 'TY':  # Start of new entry
                        if current_entry:
                            entries.append(current_entry)
                        current_entry = {field_tag: field_content}
                        current_field = field_tag
                    elif field_tag == 'ER':  # End of entry
                        if current_entry:
                            entries.append(current_entry)
                        current_entry = {}
                        current_field = None
                    else:
                        if field_tag in current_entry:
                            current_entry[field_tag] += '\n' + field_content
                        else:
                            current_entry[field_tag] = field_content
                        current_field = field_tag
                elif line and current_field:
                    current_entry[current_field] += '\n' + line
        
        if current_entry:
            entries.append(current_entry)
        
        return entries
    
    def screen_entry(self, entry: Dict, pdf_dir: Path = None) -> Tuple[bool, str, str]:
        """Screen a single entry"""
        title = entry.get('TI', 'No title')
        year = entry.get('PY', entry.get('Y1', 'Unknown'))
        abstract = entry.get('AB', '')[:1000]
        
        # Check for PDF
        pdf_path = None
        if pdf_dir and pdf_dir.exists():
            # Simple PDF matching by title words
            title_words = set(title.lower().split()[:5])
            for pdf in pdf_dir.glob("*.pdf"):
                pdf_words = set(pdf.stem.lower().split())
                if len(title_words & pdf_words) >= 2:
                    pdf_path = pdf
                    break
        
        # Build prompt
        prompt = f"""<task>
Screen this paper comparing adult/general surgeons with pediatric surgeons.
</task>

<screening_criteria>
INCLUDE if: Compares adult/general surgeons WITH pediatric surgeons, reports outcomes, 2020-2025
EXCLUDE if: Single specialty only, trainees only, simulation only, wrong date, no comparison
</screening_criteria>

<paper>
Title: {title}
Year: {year}
Abstract: {abstract}
PDF: {'Available' if pdf_path else 'Not available'}
</paper>"""
        
        if pdf_path:
            prompt += f"\n<pdf_file>{pdf_path}</pdf_file>"
        
        prompt += """

<instructions>
Reply ONLY with JSON: {"decision": "INCLUDE"/"EXCLUDE", "tag": "tag_value", "reason": "short reason"}
Tags: 1_Include_FT, 2_Exclude_SC, 3_Exclude_TR, 4_Exclude_SIM, 5_Exclude_CR, 6_Exclude_NR, 8_Exclude_Date, 11_Exclude_NoFT
</instructions>"""
        
        try:
            # Call Claude with shorter timeout
            result = subprocess.run(
                [str(self.claude_path), '--dangerously-skip-permissions', '-p', prompt],
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            # Parse response
            response = result.stdout.strip()
            json_match = re.search(r'\{[^{}]*"decision"[^{}]*\}', response, re.DOTALL)
            
            if json_match:
                data = json.loads(json_match.group())
                decision = data.get('decision', 'EXCLUDE')
                tag = data.get('tag', '6_Exclude_NR')
                reason = data.get('reason', 'No reason provided')
                
                # Update stats
                self.stats['tags'][tag] = self.stats['tags'].get(tag, 0) + 1
                
                return decision == 'INCLUDE', tag, reason
        
        except subprocess.TimeoutExpired:
            self.stats['timeouts'] += 1
            logger.warning(f"  ⏱ Timeout - using fallback")
        except Exception as e:
            logger.error(f"  ❌ Error: {e}")
        
        # Fallback screening
        return self.fallback_screen(entry, pdf_path is None)
    
    def fallback_screen(self, entry: Dict, no_pdf: bool) -> Tuple[bool, str, str]:
        """Quick rule-based fallback"""
        title = entry.get('TI', '').lower()
        year = entry.get('PY', entry.get('Y1', ''))
        abstract = entry.get('AB', '').lower()
        
        # Check year
        try:
            year_int = int(year[:4])
            if year_int < 2020 or year_int > 2025:
                return False, '8_Exclude_Date', f"Published {year_int}, outside 2020-2025"
        except:
            pass
        
        # Check for no full text
        if no_pdf and not abstract:
            return False, '11_Exclude_NoFT', "No full text or abstract available"
        
        # Check for comparison
        text = title + ' ' + abstract
        has_adult = any(k in text for k in ['adult', 'general surg'])
        has_peds = any(k in text for k in ['pediatric', 'paediatric', 'child'])
        
        if not (has_adult and has_peds):
            return False, '2_Exclude_SC', "No comparison between surgeon types"
        
        # Check exclusions
        if any(k in text for k in ['simulation', 'simulated', 'virtual']):
            return False, '4_Exclude_SIM', "Simulation study"
        
        if any(k in text for k in ['resident', 'trainee', 'fellow']):
            return False, '3_Exclude_TR', "Trainees/residents study"
        
        # Default to maybe
        return False, '7_Maybe', "Requires manual review"
    
    def screen_google_scholar(self):
        """Screen Google Scholar papers"""
        base_dir = Path(__file__).parent.parent
        ris_file = base_dir / "data" / "ris" / "google-scholar (title screened).ris"
        pdf_dir = base_dir / "data" / "pdf" / "Google Scholar"
        
        if not ris_file.exists():
            logger.error(f"RIS file not found: {ris_file}")
            return
        
        logger.info("="*60)
        logger.info("SCREENING GOOGLE SCHOLAR ABSTRACTS")
        logger.info("="*60)
        
        # Parse RIS
        entries = self.parse_ris_file(ris_file)
        logger.info(f"Found {len(entries)} entries to screen\n")
        
        # Screen entries
        included = []
        excluded = []
        
        for i, entry in enumerate(entries, 1):
            title = entry.get('TI', 'No title')[:60]
            logger.info(f"[{i}/{len(entries)}] {title}...")
            
            include, tag, reason = self.screen_entry(entry, pdf_dir)
            
            if include:
                included.append(entry)
                logger.info(f"  ✓ INCLUDED: {reason[:50]}")
                self.stats['included'] += 1
            else:
                excluded.append({'entry': entry, 'tag': tag, 'reason': reason})
                logger.info(f"  ✗ {tag}: {reason[:50]}")
                self.stats['excluded'] += 1
            
            self.stats['total'] += 1
            
            # Brief pause to avoid overwhelming Claude
            if i % 10 == 0:
                time.sleep(1)
        
        # Save outputs
        self._save_outputs(included, excluded)
    
    def _save_outputs(self, included: List[Dict], excluded: List[Dict]):
        """Save screening outputs"""
        base_dir = Path(__file__).parent.parent
        
        # Append to excluded CSV
        csv_file = base_dir / "data" / "csv" / "google-scholar-abstract-exclude.csv"
        with open(csv_file, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            for item in excluded:
                entry = item['entry']
                title_year = f"{entry.get('TI', 'No title')} ({entry.get('PY', 'Unknown')})"
                writer.writerow([item['tag'], title_year, item['reason']])
        
        logger.info(f"\n✓ Appended {len(excluded)} to {csv_file.name}")
        
        # Save included to RIS
        ris_file = base_dir / "data" / "ris" / "google-scholar (abstract screened).ris"
        with open(ris_file, 'w', encoding='utf-8') as f:
            for entry in included:
                if 'TY' in entry:
                    f.write(f"TY  - {entry['TY']}\n")
                for tag, content in entry.items():
                    if tag not in ['TY', 'ER']:
                        lines = content.split('\n')
                        f.write(f"{tag}  - {lines[0]}\n")
                        for line in lines[1:]:
                            f.write(f"{line}\n")
                f.write("ER  - \n\n")
        
        logger.info(f"✓ Saved {len(included)} included to {ris_file.name}")
        
        # Update statistics
        stats_file = base_dir / "data" / "txt" / "google-scholar-statistics.txt"
        stats_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(stats_file, 'w') as f:
            f.write("GOOGLE SCHOLAR ABSTRACT SCREENING STATISTICS\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*60 + "\n\n")
            f.write(f"Total papers screened: {self.stats['total']}\n")
            f.write(f"Included for full-text: {self.stats['included']} ")
            f.write(f"({self.stats['included']/self.stats['total']*100:.1f}%)\n")
            f.write(f"Excluded: {self.stats['excluded']} ")
            f.write(f"({self.stats['excluded']/self.stats['total']*100:.1f}%)\n")
            f.write(f"Timeouts: {self.stats['timeouts']}\n")
            f.write(f"\nExclusion breakdown:\n")
            for tag, count in sorted(self.stats['tags'].items()):
                if tag != '1_Include_FT':
                    f.write(f"  {tag}: {count}\n")
        
        logger.info(f"✓ Updated {stats_file.name}")
        
        # Print summary
        logger.info("\n" + "="*60)
        logger.info("SCREENING COMPLETE")
        logger.info("="*60)
        logger.info(f"Total: {self.stats['total']}")
        logger.info(f"Included: {self.stats['included']} ({self.stats['included']/self.stats['total']*100:.1f}%)")
        logger.info(f"Excluded: {self.stats['excluded']} ({self.stats['excluded']/self.stats['total']*100:.1f}%)")
        logger.info(f"Timeouts handled: {self.stats['timeouts']}")


def main():
    """Main function"""
    screener = QuickScreener(timeout=8)  # 8 second timeout
    
    if len(sys.argv) > 1 and sys.argv[1] == 'zotero':
        # Screen Zotero (to be implemented)
        logger.info("Zotero screening not yet implemented")
    else:
        # Default to Google Scholar
        screener.screen_google_scholar()


if __name__ == "__main__":
    main()