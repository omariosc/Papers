#!/usr/bin/env python3
"""
Collect PDFs for included papers and copy to consolidated folder
"""

import shutil
from pathlib import Path
from typing import List, Dict, Optional
import re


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


def find_pdf_for_entry(entry: Dict, pdf_files: List[Path]) -> Optional[Path]:
    """Find matching PDF for an entry using multiple strategies"""
    title = entry.get('TI', '').lower()
    year = entry.get('PY', entry.get('Y1', ''))[:4]
    doi = entry.get('DO', '')
    
    # Get first author last name
    first_author = ""
    for key in ['AU', 'A1']:
        if key in entry:
            author = entry[key].split('\n')[0] if '\n' in entry[key] else entry[key]
            # Handle different author formats
            if ',' in author:
                first_author = author.split(',')[0].strip().lower()
            else:
                # Assume last word is last name
                first_author = author.split()[-1].lower() if author.split() else ""
            break
    
    # Extract key title words (ignoring common words)
    stop_words = {'the', 'a', 'an', 'of', 'in', 'to', 'for', 'and', 'or', 'with', 'by', 'on', 'at', 'from'}
    title_words = [w for w in title.split() if w.lower() not in stop_words][:5]
    
    best_match = None
    best_score = 0
    
    for pdf in pdf_files:
        pdf_name = pdf.stem.lower()
        score = 0
        
        # Check for DOI match (highest priority)
        if doi and doi.replace('/', '_').replace(':', '_') in pdf_name:
            return pdf  # Direct match
        
        # Check for year
        if year and year in pdf.name:
            score += 2
        
        # Check for author
        if first_author and first_author in pdf_name:
            score += 3
        
        # Check for title words
        matches = sum(1 for word in title_words if word in pdf_name)
        score += matches * 2
        
        # Special bonus for multiple significant matches
        if score >= 5 and matches >= 2:
            score += 3
        
        if score > best_score:
            best_score = score
            best_match = pdf
    
    # Return match only if confidence is reasonable
    return best_match if best_score >= 4 else None


def collect_pdfs():
    """Main function to collect PDFs for included papers"""
    base_dir = Path(__file__).parent.parent
    
    # Input and output paths
    included_ris = base_dir / "data" / "ris" / "all_included.ris"
    output_dir = base_dir / "data" / "included"
    
    # PDF search directories
    pdf_dirs = [
        base_dir / "data" / "ris" / "Zotero" / "files",
        base_dir / "data" / "pdf" / "Zotero",
        base_dir / "data" / "pdf" / "Google Scholar",
        base_dir / "data" / "pdf" / "Extra"
    ]
    
    print("="*60)
    print("PDF COLLECTION FOR INCLUDED PAPERS")
    print("="*60)
    
    # Parse included papers
    entries = parse_ris_file(included_ris)
    print(f"Found {len(entries)} included papers\n")
    
    # Find all PDFs
    all_pdfs = []
    for pdf_dir in pdf_dirs:
        if pdf_dir.exists():
            pdfs = list(pdf_dir.rglob("*.pdf"))
            all_pdfs.extend(pdfs)
            print(f"Found {len(pdfs)} PDFs in {pdf_dir.name}")
    
    print(f"\nTotal PDFs available: {len(all_pdfs)}")
    
    # Create output directory
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Match and copy PDFs
    matched = 0
    not_matched = []
    
    print("\n" + "-"*60)
    print("MATCHING PAPERS TO PDFs:")
    print("-"*60)
    
    for i, entry in enumerate(entries, 1):
        title = entry.get('TI', 'No title')[:60]
        year = entry.get('PY', entry.get('Y1', ''))[:4]
        
        print(f"\n[{i}/{len(entries)}] {title}...")
        
        # Find matching PDF
        pdf_match = find_pdf_for_entry(entry, all_pdfs)
        
        if pdf_match and pdf_match.exists():
            # Create output filename
            first_author = ""
            for key in ['AU', 'A1']:
                if key in entry:
                    author = entry[key].split('\n')[0] if '\n' in entry[key] else entry[key]
                    if ',' in author:
                        first_author = author.split(',')[0].strip()
                    else:
                        first_author = author.split()[-1] if author.split() else "Unknown"
                    break
            
            # Clean filename
            clean_title = re.sub(r'[^\w\s-]', '', title)[:40]
            clean_title = re.sub(r'[-\s]+', '_', clean_title)
            
            output_name = f"{i:02d}_{first_author}_{year}_{clean_title}.pdf"
            output_path = output_dir / output_name
            
            # Copy PDF
            if not output_path.exists():
                shutil.copy2(pdf_match, output_path)
                print(f"  ✓ FOUND: {pdf_match.name}")
                print(f"  → Copied as: {output_name}")
            else:
                print(f"  ✓ Already exists: {output_name}")
            
            matched += 1
        else:
            print(f"  ✗ NOT FOUND")
            not_matched.append(f"{i}. {title} ({year})")
    
    # Summary
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Total papers: {len(entries)}")
    print(f"PDFs found: {matched} ({matched/len(entries)*100:.1f}%)")
    print(f"PDFs missing: {len(not_matched)} ({len(not_matched)/len(entries)*100:.1f}%)")
    
    if not_matched:
        print("\n" + "-"*60)
        print("PAPERS WITHOUT PDFs:")
        print("-"*60)
        for paper in not_matched:
            print(f"  {paper}")
    
    print(f"\n✓ All found PDFs copied to: {output_dir}")
    
    # Write report
    report_file = base_dir / "data" / "txt" / "pdf_collection_report.txt"
    with open(report_file, 'w') as f:
        f.write("PDF COLLECTION REPORT\n")
        f.write("="*60 + "\n\n")
        f.write(f"Total included papers: {len(entries)}\n")
        f.write(f"PDFs found and copied: {matched}\n")
        f.write(f"PDFs missing: {len(not_matched)}\n")
        f.write(f"Success rate: {matched/len(entries)*100:.1f}%\n\n")
        
        if not_matched:
            f.write("PAPERS MISSING PDFs:\n")
            for paper in not_matched:
                f.write(f"  {paper}\n")
    
    print(f"✓ Report saved: {report_file}")


if __name__ == "__main__":
    collect_pdfs()