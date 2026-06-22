#!/usr/bin/env python3
"""
Unified RIS/PDF screening system for systematic review
Compares adult/general surgeons with pediatric surgeons
"""

import subprocess
import json
import csv
import re
import argparse
import logging
from pathlib import Path
from datetime import datetime
from dataclasses import dataclass, field
from typing import List, Dict, Optional, Tuple, Set
from abc import ABC, abstractmethod
from enum import Enum

try:
    import PyPDF2
    HAS_PYPDF2 = True
except ImportError:
    HAS_PYPDF2 = False
    logger = logging.getLogger(__name__)
    logger.warning("PyPDF2 not installed. PDF extraction disabled.")


# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ExclusionTag(Enum):
    """Exclusion tags from SCREENING.md"""
    INCLUDE_FT = "1_Include_FT"  # Include for full-text review
    EXCLUDE_SC = "2_Exclude_SC"  # Single specialty/no comparison
    EXCLUDE_TR = "3_Exclude_TR"  # Trainees only
    EXCLUDE_SIM = "4_Exclude_SIM"  # Simulation only
    EXCLUDE_CR = "5_Exclude_CR"  # Case report/small sample
    EXCLUDE_NR = "6_Exclude_NR"  # Not relevant
    MAYBE = "7_Maybe"  # Uncertain - needs discussion
    
    # Additional practical tags
    EXCLUDE_DATE = "8_Exclude_Date"  # Outside date range
    EXCLUDE_LANG = "9_Exclude_Lang"  # Non-English
    ERROR = "10_Error"  # Processing error
    EXCLUDE_NO_FT = "11_Exclude_NoFT"  # No full text available


@dataclass
class RISEntry:
    """Represents a single RIS entry"""
    fields: Dict[str, str]
    title: str = ""
    year: str = ""
    abstract: str = ""
    authors: List[str] = field(default_factory=list)
    journal: str = ""
    doi: str = ""
    pdf_path: Optional[Path] = None
    
    def __post_init__(self):
        self.title = self.fields.get('TI', '')
        self.year = self.fields.get('PY', self.fields.get('Y1', 'Unknown'))
        self.abstract = self.fields.get('AB', '')
        self.journal = self.fields.get('T2', self.fields.get('JO', ''))
        self.doi = self.fields.get('DO', '')
        
        # Extract authors
        for key in ['AU', 'A1', 'A2', 'A3', 'A4']:
            if key in self.fields:
                if isinstance(self.fields[key], list):
                    self.authors.extend(self.fields[key])
                else:
                    self.authors.append(self.fields[key])


@dataclass
class ScreeningResult:
    """Result of screening a single entry"""
    entry: RISEntry
    included: bool
    tag: ExclusionTag
    reason: str
    confidence: float = 0.0
    pdf_used: bool = False


class RISParser:
    """Parses RIS files into entries"""
    
    @staticmethod
    def parse_file(file_path: Path) -> List[RISEntry]:
        """Parse RIS file into entries"""
        entries = []
        current_fields = {}
        current_field = None
        
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.rstrip('\n\r')
                
                if len(line) >= 6 and line[2:6] == '  - ':
                    field_tag = line[:2].strip()
                    field_content = line[6:]
                    
                    if field_tag == 'TY':  # Start of new entry
                        if current_fields:
                            entries.append(RISEntry(fields=current_fields))
                        current_fields = {field_tag: field_content}
                        current_field = field_tag
                    elif field_tag == 'ER':  # End of entry
                        if current_fields:
                            entries.append(RISEntry(fields=current_fields))
                        current_fields = {}
                        current_field = None
                    else:
                        if field_tag in current_fields:
                            if isinstance(current_fields[field_tag], list):
                                current_fields[field_tag].append(field_content)
                            else:
                                current_fields[field_tag] = [current_fields[field_tag], field_content]
                        else:
                            current_fields[field_tag] = field_content
                        current_field = field_tag
                elif line and current_field:
                    if isinstance(current_fields[current_field], list):
                        current_fields[current_field][-1] += '\n' + line
                    else:
                        current_fields[current_field] += '\n' + line
        
        if current_fields:
            entries.append(RISEntry(fields=current_fields))
        
        return entries


class PDFExtractor:
    """Extracts text from PDF files"""
    
    @staticmethod
    def extract_text(pdf_path: Path, max_pages: int = 3) -> str:
        """Extract text from first few pages of PDF"""
        if not HAS_PYPDF2:
            return ""
        
        try:
            with open(pdf_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                text = []
                for i in range(min(max_pages, len(reader.pages))):
                    page = reader.pages[i]
                    text.append(page.extract_text())
                return '\n'.join(text)
        except Exception as e:
            logger.warning(f"Failed to extract PDF {pdf_path}: {e}")
            return ""


class PDFMapper:
    """Maps PDF files to RIS entries"""
    
    def __init__(self, pdf_dir: Path):
        self.pdf_dir = pdf_dir
        self.mappings: Dict[str, Path] = {}
    
    def map_entries(self, entries: List[RISEntry]) -> Dict[str, Path]:
        """Map RIS entries to PDF files"""
        pdf_files = list(self.pdf_dir.rglob("*.pdf"))
        logger.info(f"Found {len(pdf_files)} PDF files")
        
        for entry in entries:
            pdf_path = self._find_pdf_for_entry(entry, pdf_files)
            if pdf_path:
                entry.pdf_path = pdf_path
                self.mappings[entry.title] = pdf_path
        
        logger.info(f"Mapped {len(self.mappings)}/{len(entries)} entries to PDFs")
        return self.mappings
    
    def _find_pdf_for_entry(self, entry: RISEntry, pdf_files: List[Path]) -> Optional[Path]:
        """Find matching PDF for an entry"""
        # Try DOI first
        if entry.doi:
            doi_clean = entry.doi.replace('/', '_').replace(':', '_')
            for pdf in pdf_files:
                if doi_clean in pdf.name:
                    return pdf
        
        # Try title match
        title_words = set(entry.title.lower().split())
        if len(title_words) > 3:
            for pdf in pdf_files:
                pdf_words = set(pdf.stem.lower().split())
                if len(title_words & pdf_words) >= min(3, len(title_words) // 2):
                    return pdf
        
        # Try first author
        if entry.authors:
            first_author = entry.authors[0].split(',')[0].lower()
            for pdf in pdf_files:
                if first_author in pdf.name.lower():
                    return pdf
        
        return None


class BaseScreener(ABC):
    """Abstract base class for screening implementations"""
    
    @abstractmethod
    def screen_entry(self, entry: RISEntry) -> ScreeningResult:
        """Screen a single entry"""
        pass
    
    def screen_entries(self, entries: List[RISEntry]) -> List[ScreeningResult]:
        """Screen multiple entries"""
        results = []
        for i, entry in enumerate(entries, 1):
            logger.info(f"Screening {i}/{len(entries)}: {entry.title[:60]}...")
            result = self.screen_entry(entry)
            results.append(result)
            
            if result.included:
                logger.info(f"  ✓ INCLUDED: {result.reason[:60]}")
            else:
                logger.info(f"  ✗ EXCLUDED ({result.tag.value}): {result.reason[:60]}")
        
        return results


class ClaudeScreener(BaseScreener):
    """Screens entries using Claude CLI"""
    
    def __init__(self, use_pdf: bool = True, timeout: int = 15, check_pdf_availability: bool = False):
        self.use_pdf = use_pdf
        self.timeout = timeout
        self.check_pdf_availability = check_pdf_availability
        self.claude_path = Path("/Users/scsoc/.claude/local/claude")
    
    def screen_entry(self, entry: RISEntry) -> ScreeningResult:
        """Screen entry using Claude"""
        # Prepare content
        content = self._prepare_content(entry)
        
        # Build prompt
        prompt = self._build_prompt(entry, content)
        
        # Call Claude
        try:
            response = self._call_claude(prompt)
            return self._parse_response(entry, response)
        except Exception as e:
            logger.error(f"Claude screening failed: {e}")
            return self._fallback_screen(entry)
    
    def _prepare_content(self, entry: RISEntry) -> str:
        """Prepare content for screening"""
        content = f"Title: {entry.title}\n"
        content += f"Year: {entry.year}\n"
        content += f"Abstract: {entry.abstract[:1500]}\n"
        
        # Check if PDF is available
        if self.check_pdf_availability:
            if entry.pdf_path and entry.pdf_path.exists():
                content += f"\nFull text available: YES (PDF at: {entry.pdf_path})\n"
            else:
                content += f"\nFull text available: NO\n"
        
        return content
    
    def _build_prompt(self, entry: RISEntry, content: str) -> str:
        """Build XML-formatted prompt for Claude"""
        # Build prompt with PDF path if available
        prompt = f"""<task>
Screen this research paper for a systematic review comparing adult/general surgeons with pediatric surgeons.
</task>

<screening_criteria>
INCLUDE if ALL are met:
- Compares adult/general surgeons WITH pediatric surgeons
- Reports measurable outcomes (skill, complications, or success metrics)
- Original research or reliable reviews (not commentary/editorial)
- Human subjects
- Published 2020-2025

EXCLUDE if ANY present:
- Single specialty only (no comparison) -> tag: 2_Exclude_SC
- Trainees/residents only -> tag: 3_Exclude_TR
- Simulation without clinical correlation -> tag: 4_Exclude_SIM
- Case reports <20 patients -> tag: 5_Exclude_CR
- Not relevant (wrong comparator/population) -> tag: 6_Exclude_NR
- Outside date range 2020-2025 -> tag: 8_Exclude_Date
- No full text available for screening -> tag: 11_Exclude_NoFT
</screening_criteria>

<paper>
{content}
</paper>
"""
        
        # Add PDF file instruction if available
        if self.use_pdf and entry.pdf_path and entry.pdf_path.exists():
            prompt += f"\n<pdf_file>{entry.pdf_path}</pdf_file>\n"
        
        prompt += """\n<instructions>
Respond with ONLY a JSON object:
{"decision": "INCLUDE" or "EXCLUDE", "tag": "tag_value", "reason": "one sentence explanation"}

Use these exact tags:
- "1_Include_FT" for inclusion
- "2_Exclude_SC" for single specialty
- "3_Exclude_TR" for trainees only
- "4_Exclude_SIM" for simulation only
- "5_Exclude_CR" for case reports
- "6_Exclude_NR" for not relevant
- "8_Exclude_Date" for wrong date range
- "11_Exclude_NoFT" for no full text available
</instructions>"""
        
        return prompt
    
    def _call_claude(self, prompt: str) -> str:
        """Call Claude CLI"""
        result = subprocess.run(
            [str(self.claude_path), '--dangerously-skip-permissions', '-p', prompt],
            capture_output=True,
            text=True,
            timeout=self.timeout
        )
        return result.stdout.strip()
    
    def _parse_response(self, entry: RISEntry, response: str) -> ScreeningResult:
        """Parse Claude's response"""
        # Extract JSON from response
        json_match = re.search(r'\{[^{}]*"decision"[^{}]*\}', response, re.DOTALL)
        
        if json_match:
            try:
                data = json.loads(json_match.group())
                decision = data.get('decision', 'EXCLUDE')
                tag_str = data.get('tag', '6_Exclude_NR')
                reason = data.get('reason', 'No reason provided')
                
                # Map tag string to enum
                tag = self._map_tag(tag_str)
                
                return ScreeningResult(
                    entry=entry,
                    included=(decision == 'INCLUDE'),
                    tag=tag,
                    reason=reason,
                    confidence=0.8,
                    pdf_used=(self.use_pdf and entry.pdf_path is not None)
                )
            except json.JSONDecodeError:
                pass
        
        return self._fallback_screen(entry)
    
    def _map_tag(self, tag_str: str) -> ExclusionTag:
        """Map tag string to enum"""
        tag_map = {
            '1_Include_FT': ExclusionTag.INCLUDE_FT,
            '2_Exclude_SC': ExclusionTag.EXCLUDE_SC,
            '3_Exclude_TR': ExclusionTag.EXCLUDE_TR,
            '4_Exclude_SIM': ExclusionTag.EXCLUDE_SIM,
            '5_Exclude_CR': ExclusionTag.EXCLUDE_CR,
            '6_Exclude_NR': ExclusionTag.EXCLUDE_NR,
            '7_Maybe': ExclusionTag.MAYBE,
            '8_Exclude_Date': ExclusionTag.EXCLUDE_DATE,
            '9_Exclude_Lang': ExclusionTag.EXCLUDE_LANG,
            '10_Error': ExclusionTag.ERROR,
            '11_Exclude_NoFT': ExclusionTag.EXCLUDE_NO_FT,
        }
        return tag_map.get(tag_str, ExclusionTag.EXCLUDE_NR)
    
    def _fallback_screen(self, entry: RISEntry) -> ScreeningResult:
        """Fallback screening based on rules"""
        # Check year
        try:
            year = int(entry.year[:4])
            if year < 2020 or year > 2025:
                return ScreeningResult(
                    entry=entry,
                    included=False,
                    tag=ExclusionTag.EXCLUDE_DATE,
                    reason=f"Published in {year}, outside 2020-2025 range",
                    confidence=1.0
                )
        except:
            pass
        
        # Check keywords in title/abstract
        text = (entry.title + ' ' + entry.abstract).lower()
        
        # Must have both adult/general AND pediatric
        has_adult = any(term in text for term in ['adult', 'general surg'])
        has_pediatric = any(term in text for term in ['pediatric', 'paediatric', 'child'])
        
        if not (has_adult and has_pediatric):
            return ScreeningResult(
                entry=entry,
                included=False,
                tag=ExclusionTag.EXCLUDE_SC,
                reason="Does not compare adult/general with pediatric surgeons",
                confidence=0.6
            )
        
        # Check for exclusion keywords
        if any(term in text for term in ['simulation', 'simulated', 'vr', 'virtual reality']):
            return ScreeningResult(
                entry=entry,
                included=False,
                tag=ExclusionTag.EXCLUDE_SIM,
                reason="Simulation study",
                confidence=0.7
            )
        
        if any(term in text for term in ['resident', 'trainee', 'fellow', 'training program']):
            return ScreeningResult(
                entry=entry,
                included=False,
                tag=ExclusionTag.EXCLUDE_TR,
                reason="Focuses on trainees/residents",
                confidence=0.7
            )
        
        # Default to maybe if unsure
        return ScreeningResult(
            entry=entry,
            included=False,
            tag=ExclusionTag.MAYBE,
            reason="Requires manual review",
            confidence=0.3
        )


class ScreeningPipeline:
    """Main pipeline for screening multiple sources"""
    
    def __init__(self, base_dir: Path):
        self.base_dir = base_dir
        self.data_dir = base_dir / "data"
        self.ris_dir = self.data_dir / "ris"
        self.pdf_dir = self.data_dir / "pdf"
        self.csv_dir = self.data_dir / "csv"
        
        # Ensure directories exist
        self.csv_dir.mkdir(parents=True, exist_ok=True)
    
    def screen_source(self, source_name: str, use_pdf: bool = True, 
                     check_pdf_availability: bool = False) -> Tuple[List[ScreeningResult], Dict]:
        """Screen a single source"""
        logger.info(f"\n{'='*60}")
        logger.info(f"SCREENING: {source_name}")
        logger.info(f"{'='*60}")
        
        # Find RIS file
        ris_path = self._find_ris_file(source_name)
        if not ris_path:
            logger.error(f"RIS file not found for {source_name}")
            return [], {}
        
        # Parse RIS
        logger.info(f"Parsing {ris_path}...")
        entries = RISParser.parse_file(ris_path)
        logger.info(f"Found {len(entries)} entries")
        
        # Map PDFs if requested
        if use_pdf:
            pdf_mapper = PDFMapper(self.pdf_dir / source_name)
            pdf_mapper.map_entries(entries)
        
        # Screen entries
        screener = ClaudeScreener(use_pdf=use_pdf, check_pdf_availability=check_pdf_availability)
        results = screener.screen_entries(entries)
        
        # Generate statistics
        stats = self._calculate_statistics(results)
        
        # Save outputs for Google Scholar differently
        if source_name.lower().replace(' ', '_') == 'google_scholar':
            self._save_google_scholar_outputs(results, stats)
        else:
            self._save_outputs(source_name, results, stats)
        
        return results, stats
    
    def screen_all(self, sources: List[str] = None) -> Dict:
        """Screen all sources"""
        if sources is None:
            sources = ['Zotero', 'Google Scholar', 'Extra']
        
        all_stats = {}
        all_results = []
        
        for source in sources:
            results, stats = self.screen_source(source)
            all_stats[source] = stats
            all_results.extend(results)
        
        # Generate combined statistics
        combined_stats = self._calculate_statistics(all_results)
        all_stats['Combined'] = combined_stats
        
        # Save combined outputs
        self._save_combined_outputs(all_results, all_stats)
        
        return all_stats
    
    def _find_ris_file(self, source_name: str) -> Optional[Path]:
        """Find RIS file for source"""
        # Try exact path first
        exact_path = self.ris_dir / source_name / f"{source_name}.ris"
        if exact_path.exists():
            return exact_path
        
        # Try lowercase
        lower_path = self.ris_dir / source_name.lower() / f"{source_name.lower()}.ris"
        if lower_path.exists():
            return lower_path
        
        # Search for any RIS file in source directory
        source_dir = self.ris_dir / source_name
        if source_dir.exists():
            ris_files = list(source_dir.glob("*.ris"))
            if ris_files:
                return ris_files[0]
        
        return None
    
    def _calculate_statistics(self, results: List[ScreeningResult]) -> Dict:
        """Calculate screening statistics"""
        total = len(results)
        included = sum(1 for r in results if r.included)
        excluded = total - included
        
        # Count by tag
        tag_counts = {}
        for result in results:
            tag_name = result.tag.value
            tag_counts[tag_name] = tag_counts.get(tag_name, 0) + 1
        
        # Calculate percentages
        stats = {
            'total': total,
            'included': included,
            'excluded': excluded,
            'inclusion_rate': (included / total * 100) if total > 0 else 0,
            'exclusion_rate': (excluded / total * 100) if total > 0 else 0,
            'tags': tag_counts,
            'pdf_used': sum(1 for r in results if r.pdf_used),
            'pdf_rate': (sum(1 for r in results if r.pdf_used) / total * 100) if total > 0 else 0
        }
        
        return stats
    
    def _save_outputs(self, source_name: str, results: List[ScreeningResult], stats: Dict):
        """Save screening outputs"""
        # Save included entries to RIS
        output_ris = self.ris_dir / f"{source_name.lower().replace(' ', '_')}_screened.ris"
        self._save_included_ris(results, output_ris)
        
        # Save excluded entries to CSV
        output_csv = self.csv_dir / f"{source_name.lower().replace(' ', '_')}_excluded.csv"
        self._save_excluded_csv(results, output_csv)
        
        # Save statistics
        stats_file = self.csv_dir / f"{source_name.lower().replace(' ', '_')}_stats.json"
        with open(stats_file, 'w') as f:
            json.dump(stats, f, indent=2)
        
        logger.info(f"Outputs saved:")
        logger.info(f"  - Included RIS: {output_ris}")
        logger.info(f"  - Excluded CSV: {output_csv}")
        logger.info(f"  - Statistics: {stats_file}")
    
    def _save_included_ris(self, results: List[ScreeningResult], output_path: Path):
        """Save included entries to RIS file"""
        included = [r for r in results if r.included]
        
        with open(output_path, 'w', encoding='utf-8') as f:
            for result in included:
                entry = result.entry
                # Write TY first
                if 'TY' in entry.fields:
                    f.write(f"TY  - {entry.fields['TY']}\n")
                
                # Write other fields
                for tag, content in entry.fields.items():
                    if tag not in ['TY', 'ER']:
                        if isinstance(content, list):
                            for item in content:
                                f.write(f"{tag}  - {item}\n")
                        else:
                            lines = content.split('\n')
                            f.write(f"{tag}  - {lines[0]}\n")
                            for line in lines[1:]:
                                f.write(f"{line}\n")
                
                f.write("ER  - \n\n")
        
        logger.info(f"Saved {len(included)} included entries")
    
    def _save_excluded_csv(self, results: List[ScreeningResult], output_path: Path):
        """Save excluded entries to CSV"""
        excluded = [r for r in results if not r.included]
        
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['Title', 'Year', 'Tag', 'Reason', 'Confidence', 'PDF_Used'])
            
            for result in excluded:
                writer.writerow([
                    result.entry.title,
                    result.entry.year,
                    result.tag.value,
                    result.reason,
                    f"{result.confidence:.2f}",
                    'Yes' if result.pdf_used else 'No'
                ])
        
        logger.info(f"Saved {len(excluded)} excluded entries")
    
    def _save_combined_outputs(self, results: List[ScreeningResult], all_stats: Dict):
        """Save combined outputs from all sources"""
        # Save combined statistics
        stats_file = self.csv_dir / "combined_stats.json"
        with open(stats_file, 'w') as f:
            json.dump(all_stats, f, indent=2)
        
        # Save summary report
        report_file = self.csv_dir / "screening_report.txt"
        with open(report_file, 'w') as f:
            f.write("SYSTEMATIC REVIEW SCREENING REPORT\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*60 + "\n\n")
            
            for source, stats in all_stats.items():
                f.write(f"{source}:\n")
                f.write(f"  Total: {stats['total']}\n")
                f.write(f"  Included: {stats['included']} ({stats['inclusion_rate']:.1f}%)\n")
                f.write(f"  Excluded: {stats['excluded']} ({stats['exclusion_rate']:.1f}%)\n")
                f.write(f"  PDFs used: {stats['pdf_used']} ({stats['pdf_rate']:.1f}%)\n")
                f.write(f"  Tags:\n")
                for tag, count in sorted(stats['tags'].items()):
                    f.write(f"    {tag}: {count}\n")
                f.write("\n")
        
        logger.info(f"Combined report saved to {report_file}")
    
    def _save_google_scholar_outputs(self, results: List[ScreeningResult], stats: Dict):
        """Save Google Scholar specific outputs"""
        # Append to existing excluded CSV (matching existing format)
        excluded_csv = self.csv_dir / "google-scholar-abstract-exclude.csv"
        excluded = [r for r in results if not r.included]
        
        with open(excluded_csv, 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            # Match existing format: Tag, Title, Reason
            for result in excluded:
                title_with_year = f"{result.entry.title} ({result.entry.year})"
                writer.writerow([
                    result.tag.value,
                    title_with_year,
                    result.reason
                ])
        
        logger.info(f"Appended {len(excluded)} excluded entries to {excluded_csv}")
        
        # Save included to RIS
        included_ris = self.ris_dir / "google-scholar (abstract screened).ris"
        self._save_included_ris(results, included_ris)
        
        # Update statistics file
        stats_file = self.data_dir / "txt" / "google-scholar-statistics.txt"
        stats_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(stats_file, 'w') as f:
            f.write("GOOGLE SCHOLAR SCREENING STATISTICS\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("="*60 + "\n\n")
            f.write(f"Total papers screened: {stats['total']}\n")
            f.write(f"Included for full-text review: {stats['included']} ({stats['inclusion_rate']:.1f}%)\n")
            f.write(f"Excluded: {stats['excluded']} ({stats['exclusion_rate']:.1f}%)\n")
            f.write(f"\nExclusion breakdown:\n")
            for tag, count in sorted(stats['tags'].items()):
                if tag != '1_Include_FT':
                    f.write(f"  {tag}: {count}\n")
            f.write(f"\nPDFs used: {stats['pdf_used']} ({stats['pdf_rate']:.1f}%)\n")
        
        logger.info(f"Statistics saved to {stats_file}")


def main():
    """Main CLI interface"""
    parser = argparse.ArgumentParser(description='Unified RIS/PDF screening system')
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Screen command
    screen_parser = subparsers.add_parser('screen', help='Screen a single source')
    screen_parser.add_argument('source', choices=['Zotero', 'Google Scholar', 'Extra'],
                              help='Source to screen')
    screen_parser.add_argument('--no-pdf', action='store_true',
                              help='Skip PDF extraction')
    
    # Screen all command
    screen_all_parser = subparsers.add_parser('all', help='Screen all sources')
    screen_all_parser.add_argument('--sources', nargs='+',
                                   choices=['Zotero', 'Google Scholar', 'Extra'],
                                   help='Sources to screen (default: all)')
    
    # Parse arguments
    args = parser.parse_args()
    
    # Initialize pipeline
    base_dir = Path(__file__).parent.parent
    pipeline = ScreeningPipeline(base_dir)
    
    # Execute command
    if args.command == 'screen':
        results, stats = pipeline.screen_source(args.source, use_pdf=not args.no_pdf)
        print(f"\nScreening complete for {args.source}:")
        print(f"  Included: {stats['included']}/{stats['total']} ({stats['inclusion_rate']:.1f}%)")
        print(f"  Excluded: {stats['excluded']}/{stats['total']} ({stats['exclusion_rate']:.1f}%)")
    
    elif args.command == 'all':
        all_stats = pipeline.screen_all(args.sources)
        print("\nScreening complete for all sources")
        print(f"See {pipeline.csv_dir}/screening_report.txt for details")
    
    else:
        parser.print_help()


if __name__ == "__main__":
    main()