#!/usr/bin/env python3
"""
Fast rule-based screening for Google Scholar and Zotero
"""

import csv
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Tuple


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


def screen_entry(entry: Dict) -> Tuple[bool, str, str]:
    """Rule-based screening"""
    title = entry.get('TI', '').lower()
    year = entry.get('PY', entry.get('Y1', ''))
    abstract = entry.get('AB', '').lower()
    
    # Check year first
    try:
        year_int = int(year[:4])
        if year_int < 2020 or year_int > 2025:
            return False, '8_Exclude_Date', f"Published {year_int}, outside 2020-2025"
    except:
        pass
    
    # Combine text for searching
    text = title + ' ' + abstract
    
    # Must have BOTH adult/general AND pediatric
    adult_terms = ['adult surg', 'general surg', 'adult trauma', 'generalist']
    peds_terms = ['pediatric surg', 'paediatric surg', 'children\'s surg', 'pediatric specialist']
    
    has_adult = any(term in text for term in adult_terms)
    has_peds = any(term in text for term in peds_terms)
    
    # Check for comparison keywords
    compare_terms = ['compar', 'versus', ' vs ', 'between', 'difference']
    has_comparison = any(term in text for term in compare_terms)
    
    # Strong inclusion criteria
    if has_adult and has_peds and has_comparison:
        # Check for exclusions first
        if 'simulation' in text or 'simulated' in text or 'virtual' in text:
            return False, '4_Exclude_SIM', "Simulation study"
        if 'resident' in text or 'trainee' in text or 'fellow' in text:
            return False, '3_Exclude_TR', "Trainees/residents study"
        if 'case report' in text or 'case series' in text:
            return False, '5_Exclude_CR', "Case report/series"
        
        # Likely good paper
        return True, '1_Include_FT', "Compares adult/general with pediatric surgeons"
    
    # Check if it's single specialty
    if (has_peds and not has_adult) or (has_adult and not has_peds):
        return False, '2_Exclude_SC', "Single specialty only, no comparison"
    
    # Check other exclusions
    if not abstract:
        return False, '11_Exclude_NoFT', "No abstract available"
    
    # Default to not relevant
    return False, '6_Exclude_NR', "Does not compare surgeon types"


def screen_google_scholar():
    """Screen Google Scholar papers"""
    base_dir = Path(__file__).parent.parent
    ris_file = base_dir / "data" / "ris" / "google-scholar (title screened).ris"
    
    print("="*60)
    print("FAST SCREENING: GOOGLE SCHOLAR")
    print("="*60)
    
    # Parse RIS
    entries = parse_ris_file(ris_file)
    print(f"Found {len(entries)} entries\n")
    
    # Screen entries
    included = []
    excluded = []
    stats = {'total': len(entries), 'tags': {}}
    
    for i, entry in enumerate(entries, 1):
        title = entry.get('TI', 'No title')[:60]
        include, tag, reason = screen_entry(entry)
        
        if include:
            included.append(entry)
            print(f"[{i}/{len(entries)}] ✓ {title}")
        else:
            excluded.append({'entry': entry, 'tag': tag, 'reason': reason})
            print(f"[{i}/{len(entries)}] ✗ {tag}: {title}")
        
        stats['tags'][tag] = stats['tags'].get(tag, 0) + 1
    
    # Save outputs
    # Append to excluded CSV
    csv_file = base_dir / "data" / "csv" / "google-scholar-abstract-exclude.csv"
    with open(csv_file, 'a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        for item in excluded:
            entry = item['entry']
            title_year = f"{entry.get('TI', 'No title')} ({entry.get('PY', 'Unknown')})"
            writer.writerow([item['tag'], title_year, item['reason']])
    
    # Save included to RIS
    ris_out = base_dir / "data" / "ris" / "google-scholar (abstract screened).ris"
    with open(ris_out, 'w', encoding='utf-8') as f:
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
    
    # Update statistics
    stats_file = base_dir / "data" / "txt" / "google-scholar-statistics.txt"
    with open(stats_file, 'w') as f:
        f.write("GOOGLE SCHOLAR ABSTRACT SCREENING STATISTICS\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*60 + "\n\n")
        f.write(f"Total papers screened: {stats['total']}\n")
        f.write(f"Included for full-text: {len(included)} ({len(included)/stats['total']*100:.1f}%)\n")
        f.write(f"Excluded: {len(excluded)} ({len(excluded)/stats['total']*100:.1f}%)\n")
        f.write(f"\nExclusion breakdown:\n")
        for tag, count in sorted(stats['tags'].items()):
            if tag != '1_Include_FT':
                f.write(f"  {tag}: {count}\n")
    
    print(f"\n✓ Saved {len(excluded)} excluded to {csv_file.name}")
    print(f"✓ Saved {len(included)} included to {ris_out.name}")
    print(f"✓ Updated {stats_file.name}")
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Total: {stats['total']}")
    print(f"Included: {len(included)} ({len(included)/stats['total']*100:.1f}%)")
    print(f"Excluded: {len(excluded)} ({len(excluded)/stats['total']*100:.1f}%)")


def screen_zotero():
    """Screen Zotero papers"""
    base_dir = Path(__file__).parent.parent
    ris_file = base_dir / "data" / "ris" / "Zotero" / "Zotero.ris"
    
    if not ris_file.exists():
        print(f"Zotero RIS not found at {ris_file}")
        return
    
    print("="*60)
    print("FAST SCREENING: ZOTERO")
    print("="*60)
    
    # Parse RIS
    entries = parse_ris_file(ris_file)
    print(f"Found {len(entries)} entries\n")
    
    # Screen entries
    included = []
    excluded = []
    stats = {'total': len(entries), 'tags': {}}
    
    for i, entry in enumerate(entries, 1):
        title = entry.get('TI', 'No title')[:60]
        include, tag, reason = screen_entry(entry)
        
        if include:
            included.append(entry)
            print(f"[{i}/{len(entries)}] ✓ {title}")
        else:
            excluded.append({'entry': entry, 'tag': tag, 'reason': reason})
            print(f"[{i}/{len(entries)}] ✗ {tag}: {title}")
        
        stats['tags'][tag] = stats['tags'].get(tag, 0) + 1
    
    # Save outputs
    # Save excluded to CSV
    csv_file = base_dir / "data" / "csv" / "zotero-exclude.csv"
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Title', 'Year', 'Tag', 'Reason'])
        for item in excluded:
            entry = item['entry']
            writer.writerow([
                entry.get('TI', 'No title'),
                entry.get('PY', entry.get('Y1', 'Unknown')),
                item['tag'],
                item['reason']
            ])
    
    # Save included to RIS
    ris_out = base_dir / "data" / "ris" / "zotero (screened).ris"
    with open(ris_out, 'w', encoding='utf-8') as f:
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
    
    # Save statistics
    stats_file = base_dir / "data" / "txt" / "zotero-statistics.txt"
    stats_file.parent.mkdir(parents=True, exist_ok=True)
    with open(stats_file, 'w') as f:
        f.write("ZOTERO SCREENING STATISTICS\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("="*60 + "\n\n")
        f.write(f"Total papers screened: {stats['total']}\n")
        f.write(f"Included: {len(included)} ({len(included)/stats['total']*100:.1f}%)\n")
        f.write(f"Excluded: {len(excluded)} ({len(excluded)/stats['total']*100:.1f}%)\n")
        f.write(f"\nExclusion breakdown:\n")
        for tag, count in sorted(stats['tags'].items()):
            if tag != '1_Include_FT':
                f.write(f"  {tag}: {count}\n")
    
    print(f"\n✓ Saved {len(excluded)} excluded to {csv_file.name}")
    print(f"✓ Saved {len(included)} included to {ris_out.name}")
    print(f"✓ Updated {stats_file.name}")
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Total: {stats['total']}")
    print(f"Included: {len(included)} ({len(included)/stats['total']*100:.1f}%)")
    print(f"Excluded: {len(excluded)} ({len(excluded)/stats['total']*100:.1f}%)")


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == 'zotero':
        screen_zotero()
    else:
        screen_google_scholar()