#!/usr/bin/env python3
"""
Merge included RIS files and collect associated PDFs
"""

import shutil
from pathlib import Path
from datetime import datetime
from typing import List, Dict
import json


def parse_ris_file(file_path: Path) -> List[Dict]:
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


def write_ris_entries(entries: List[Dict], output_path: Path):
    """Write RIS entries to file"""
    with open(output_path, 'w', encoding='utf-8') as f:
        for entry in entries:
            if 'TY' in entry:
                f.write(f"TY  - {entry['TY']}\n")
            for tag, content in entry.items():
                if tag not in ['TY', 'ER']:
                    lines = content.split('\n')
                    f.write(f"{tag}  - {lines[0]}\n")
                    for line in lines[1:]:
                        f.write(f"{line}\n")
            f.write("ER  - \n\n")


def find_pdf_for_entry(entry: Dict, pdf_dirs: List[Path]) -> Path:
    """Find matching PDF for an entry"""
    title = entry.get('TI', '').lower()
    doi = entry.get('DO', '')
    
    # Get first author last name
    first_author = ""
    for key in ['AU', 'A1']:
        if key in entry:
            author = entry[key].split('\n')[0] if '\n' in entry[key] else entry[key]
            first_author = author.split(',')[0].lower()
            break
    
    for pdf_dir in pdf_dirs:
        if not pdf_dir.exists():
            continue
        
        for pdf in pdf_dir.glob("*.pdf"):
            pdf_name = pdf.stem.lower()
            
            # Try DOI match
            if doi and doi.replace('/', '_').replace(':', '_') in pdf_name:
                return pdf
            
            # Try title words match
            title_words = set(title.split()[:5])
            pdf_words = set(pdf_name.split())
            if len(title_words & pdf_words) >= 3:
                return pdf
            
            # Try author match
            if first_author and first_author in pdf_name:
                return pdf
    
    return None


def load_exclusion_stats():
    """Load exclusion statistics from CSV files"""
    base_dir = Path(__file__).parent.parent
    
    exclusion_stats = {}
    
    # Load Zotero exclusions
    zotero_csv = base_dir / "data" / "csv" / "zotero-exclude.csv"
    if zotero_csv.exists():
        with open(zotero_csv, 'r', encoding='utf-8') as f:
            import csv
            reader = csv.DictReader(f)
            zotero_tags = {}
            for row in reader:
                tag = row.get('Tag', '')
                zotero_tags[tag] = zotero_tags.get(tag, 0) + 1
            exclusion_stats['Zotero'] = zotero_tags
    
    # Load Google Scholar exclusions
    gs_csv = base_dir / "data" / "csv" / "google-scholar-abstract-exclude.csv"
    if gs_csv.exists():
        with open(gs_csv, 'r', encoding='utf-8') as f:
            import csv
            reader = csv.reader(f)
            next(reader)  # Skip header
            gs_tags = {}
            for row in reader:
                if len(row) >= 1:
                    tag = row[0]
                    gs_tags[tag] = gs_tags.get(tag, 0) + 1
            exclusion_stats['Google Scholar'] = gs_tags
    
    # Load Extra exclusions
    extra_csv = base_dir / "data" / "csv" / "extra-exclude.csv"
    if extra_csv.exists():
        with open(extra_csv, 'r', encoding='utf-8') as f:
            import csv
            reader = csv.DictReader(f)
            extra_tags = {}
            for row in reader:
                tag = row.get('Tag', '')
                extra_tags[tag] = extra_tags.get(tag, 0) + 1
            exclusion_stats['Extra'] = extra_tags
    
    return exclusion_stats


def merge_included_papers():
    """Merge all included RIS files and collect PDFs"""
    base_dir = Path(__file__).parent.parent
    
    # Define input files
    included_ris = [
        base_dir / "data" / "ris" / "zotero (screened).ris",
        base_dir / "data" / "ris" / "google-scholar (abstract screened).ris",
        base_dir / "data" / "ris" / "extra (screened).ris"
    ]
    
    # PDF directories to search
    pdf_dirs = [
        base_dir / "data" / "pdf" / "Zotero",
        base_dir / "data" / "pdf" / "Google Scholar",
        base_dir / "data" / "pdf" / "Extra"
    ]
    
    # Output locations
    merged_ris = base_dir / "data" / "ris" / "all_included.ris"
    pdf_output_dir = base_dir / "data" / "pdf" / "included"
    report_file = base_dir / "data" / "txt" / "merge_report.txt"
    
    print("="*60)
    print("MERGING INCLUDED PAPERS")
    print("="*60)
    
    # Collect all entries
    all_entries = []
    source_counts = {}
    
    for ris_file in included_ris:
        if ris_file.exists():
            entries = parse_ris_file(ris_file)
            source_name = ris_file.stem.replace(' (screened)', '').replace(' (abstract screened)', '')
            source_counts[source_name] = len(entries)
            all_entries.extend(entries)
            print(f"✓ {source_name}: {len(entries)} papers")
        else:
            print(f"✗ Not found: {ris_file}")
    
    # Remove duplicates based on title
    unique_entries = {}
    for entry in all_entries:
        title = entry.get('TI', 'No title')
        if title not in unique_entries:
            unique_entries[title] = entry
    
    duplicates_removed = len(all_entries) - len(unique_entries)
    
    # Write merged RIS
    write_ris_entries(list(unique_entries.values()), merged_ris)
    print(f"\n✓ Merged RIS: {len(unique_entries)} unique papers")
    print(f"  ({duplicates_removed} duplicates removed)")
    
    # Collect PDFs
    pdf_output_dir.mkdir(parents=True, exist_ok=True)
    pdf_stats = {'found': 0, 'not_found': 0, 'copied': 0}
    missing_pdfs = []
    
    print("\nCollecting PDFs...")
    for title, entry in unique_entries.items():
        pdf_path = find_pdf_for_entry(entry, pdf_dirs)
        
        if pdf_path and pdf_path.exists():
            # Copy PDF to included directory
            year = entry.get('PY', entry.get('Y1', 'Unknown'))[:4]
            first_author = ""
            for key in ['AU', 'A1']:
                if key in entry:
                    author = entry[key].split('\n')[0] if '\n' in entry[key] else entry[key]
                    first_author = author.split(',')[0]
                    break
            
            # Create filename: Author_Year_ShortTitle.pdf
            short_title = '_'.join(title.split()[:5])
            new_name = f"{first_author}_{year}_{short_title}.pdf"
            new_name = "".join(c for c in new_name if c.isalnum() or c in '_- ')[:100] + ".pdf"
            
            output_path = pdf_output_dir / new_name
            if not output_path.exists():
                shutil.copy2(pdf_path, output_path)
                pdf_stats['copied'] += 1
            pdf_stats['found'] += 1
        else:
            pdf_stats['not_found'] += 1
            missing_pdfs.append(title[:60])
    
    print(f"✓ PDFs found: {pdf_stats['found']}/{len(unique_entries)}")
    print(f"✓ PDFs copied: {pdf_stats['copied']}")
    
    # Load exclusion statistics
    exclusion_stats = load_exclusion_stats()
    
    # Write report
    with open(report_file, 'w') as f:
        f.write("COMPREHENSIVE MERGE AND SCREENING REPORT\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*60 + "\n\n")
        
        f.write("INCLUSION BREAKDOWN BY SOURCE:\n")
        for source, count in source_counts.items():
            f.write(f"  {source}: {count} papers included\n")
        
        f.write(f"\nTOTAL MERGED: {len(unique_entries)} unique papers\n")
        f.write(f"DUPLICATES REMOVED: {duplicates_removed}\n")
        f.write("="*60 + "\n\n")
        
        f.write("EXCLUSION BREAKDOWN BY SOURCE AND REASON:\n\n")
        
        # Define tag descriptions
        tag_descriptions = {
            '1_Include_FT': 'Include for full-text review',
            '2_Exclude_SC': 'Single specialty/no comparison',
            '3_Exclude_TR': 'Trainees/residents only',
            '4_Exclude_SIM': 'Simulation only',
            '5_Exclude_CR': 'Case report/small sample',
            '6_Exclude_NR': 'Not relevant',
            '7_Maybe': 'Uncertain - needs discussion',
            '8_Exclude_Date': 'Outside date range (2020-2025)',
            '9_Exclude_Lang': 'Non-English',
            '10_Error': 'Processing error',
            '11_Exclude_NoFT': 'No full text available'
        }
        
        total_exclusions = {}
        
        for source, tags in exclusion_stats.items():
            f.write(f"{source.upper()} EXCLUSIONS:\n")
            total_excluded = sum(tags.values())
            f.write(f"Total excluded: {total_excluded}\n")
            
            # Sort by count
            sorted_tags = sorted(tags.items(), key=lambda x: x[1], reverse=True)
            for tag, count in sorted_tags:
                description = tag_descriptions.get(tag, tag)
                percentage = (count / total_excluded * 100) if total_excluded > 0 else 0
                f.write(f"  {tag}: {count} ({percentage:.1f}%) - {description}\n")
                
                # Add to total
                total_exclusions[tag] = total_exclusions.get(tag, 0) + count
            f.write("\n")
        
        # Overall exclusion summary
        f.write("="*60 + "\n")
        f.write("OVERALL EXCLUSION SUMMARY:\n")
        total_all_exclusions = sum(total_exclusions.values())
        sorted_total = sorted(total_exclusions.items(), key=lambda x: x[1], reverse=True)
        for tag, count in sorted_total:
            description = tag_descriptions.get(tag, tag)
            percentage = (count / total_all_exclusions * 100) if total_all_exclusions > 0 else 0
            f.write(f"  {tag}: {count} ({percentage:.1f}%) - {description}\n")
        
        f.write(f"\nTotal papers excluded: {total_all_exclusions}\n")
        f.write(f"Total papers included: {len(unique_entries)}\n")
        f.write(f"Overall inclusion rate: {len(unique_entries)/(total_all_exclusions + len(unique_entries))*100:.1f}%\n")
        
        f.write("\n" + "="*60 + "\n")
        f.write("PDF COLLECTION STATUS:\n")
        f.write(f"  Found: {pdf_stats['found']}\n")
        f.write(f"  Not found: {pdf_stats['not_found']}\n")
        f.write(f"  Copied to included/: {pdf_stats['copied']}\n\n")
        
        if missing_pdfs:
            f.write("PAPERS MISSING PDFs:\n")
            for i, title in enumerate(missing_pdfs, 1):
                f.write(f"  {i}. {title}\n")
    
    print(f"\n✓ Report saved: {report_file}")
    print(f"✓ Merged RIS: {merged_ris}")
    print(f"✓ PDFs collected: {pdf_output_dir}")
    
    # Print summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Total unique papers: {len(unique_entries)}")
    print(f"PDFs available: {pdf_stats['found']} ({pdf_stats['found']/len(unique_entries)*100:.1f}%)")
    print(f"PDFs missing: {pdf_stats['not_found']} ({pdf_stats['not_found']/len(unique_entries)*100:.1f}%)")


if __name__ == "__main__":
    merge_included_papers()