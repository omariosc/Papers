#!/usr/bin/env python3
"""
Quick cataloging script to extract key paper information from Zotero CSVs
"""

import csv
import re
from pathlib import Path

def extract_paper_info(csv_path):
    """Extract key fields from CSV"""
    papers = []

    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            paper = {
                'key': row.get('Key', ''),
                'title': row.get('Title', ''),
                'author': row.get('Author', ''),
                'year': row.get('Publication Year', ''),
                'doi': row.get('DOI', ''),
                'abstract': row.get('Abstract Note', '')[:500] if row.get('Abstract Note') else '',  # First 500 chars
                'file': row.get('File Attachments', ''),
                'url': row.get('Url', ''),
                'type': row.get('Item Type', ''),
                'journal': row.get('Publication Title', ''),
            }

            # Check for LMIC keywords
            text = f"{paper['title']} {paper['abstract']}".lower()
            lmic_keywords = ['lmic', 'low-income', 'resource-constrained', 'edge', 'mobile', 'quantization',
                            'optimization', 'deployment', 'low-cost', 'developing']
            paper['lmic_relevant'] = any(kw in text for kw in lmic_keywords)

            # Check for skill assessment keywords
            skill_keywords = ['skill assessment', 'skill evaluation', 'surgical skill', 'proficiency',
                             'expertise', 'competency', 'osats', 'gears', 'objective assessment']
            paper['skill_relevant'] = any(kw in text for kw in skill_keywords)

            # Check for dataset keywords
            dataset_keywords = ['dataset', 'jigsaws', 'cholec80', 'm2cai', 'heichole', 'endovis',
                               'benchmark', 'public data']
            paper['dataset_relevant'] = any(kw in text for kw in dataset_keywords)

            # Check if has accessible file or URL
            paper['accessible'] = bool(paper['file'] or paper['url'])

            papers.append(paper)

    return papers

def main():
    csv_dir = Path('/Users/scsoc/Downloads')
    csv_files = {
        'tracking': csv_dir / 'tracking.csv',
        'pose': csv_dir / 'pose.csv',
        'datasets': csv_dir / 'datasets.csv',
        'datasets-2': csv_dir / 'datasets-2.csv',
        'metrics': csv_dir / 'metrics.csv',
        'reviews': csv_dir / 'reviews.csv',
    }

    all_papers = {}
    stats = {
        'total': 0,
        'with_files': 0,
        'with_urls': 0,
        'lmic_relevant': 0,
        'skill_relevant': 0,
        'dataset_relevant': 0,
    }

    for name, path in csv_files.items():
        if path.exists():
            papers = extract_paper_info(path)
            all_papers[name] = papers

            print(f"\n{'='*60}")
            print(f"CSV: {name}.csv ({len(papers)} papers)")
            print(f"{'='*60}")

            stats['total'] += len(papers)
            stats['with_files'] += sum(1 for p in papers if p['file'])
            stats['with_urls'] += sum(1 for p in papers if p['url'])
            stats['lmic_relevant'] += sum(1 for p in papers if p['lmic_relevant'])
            stats['skill_relevant'] += sum(1 for p in papers if p['skill_relevant'])
            stats['dataset_relevant'] += sum(1 for p in papers if p['dataset_relevant'])

            # Show top 5 papers
            for i, paper in enumerate(papers[:5], 1):
                print(f"\n{i}. {paper['title'][:80]}")
                print(f"   Author: {paper['author'][:50]} ({paper['year']})")
                print(f"   Accessible: {'✓' if paper['accessible'] else '✗'} | "
                      f"LMIC: {'✓' if paper['lmic_relevant'] else '✗'} | "
                      f"Skill: {'✓' if paper['skill_relevant'] else '✗'} | "
                      f"Dataset: {'✓' if paper['dataset_relevant'] else '✗'}")

    print(f"\n\n{'='*60}")
    print(f"OVERALL STATISTICS")
    print(f"{'='*60}")
    print(f"Total papers cataloged: {stats['total']}")
    print(f"Papers with PDF files: {stats['with_files']} ({stats['with_files']/stats['total']*100:.1f}%)")
    print(f"Papers with URLs: {stats['with_urls']} ({stats['with_urls']/stats['total']*100:.1f}%)")
    print(f"LMIC-relevant papers: {stats['lmic_relevant']} ({stats['lmic_relevant']/stats['total']*100:.1f}%)")
    print(f"Skill assessment papers: {stats['skill_relevant']} ({stats['skill_relevant']/stats['total']*100:.1f}%)")
    print(f"Dataset papers: {stats['dataset_relevant']} ({stats['dataset_relevant']/stats['total']*100:.1f}%)")

    # Priority papers for deep analysis
    print(f"\n\n{'='*60}")
    print(f"PRIORITY PAPERS FOR DEEP ANALYSIS")
    print(f"{'='*60}")

    # Skill assessment priority
    skill_papers = []
    for name, papers in all_papers.items():
        for p in papers:
            if p['skill_relevant'] and p['accessible']:
                skill_papers.append((name, p))

    print(f"\n1. SKILL ASSESSMENT (CRITICAL - NO REFS):")
    print(f"   Found {len(skill_papers)} accessible papers")
    for i, (csv_name, p) in enumerate(skill_papers[:20], 1):
        print(f"   {i}. [{csv_name}] {p['title'][:70]} ({p['year']})")

    # LMIC deployment priority
    lmic_papers = []
    for name, papers in all_papers.items():
        for p in papers:
            if p['lmic_relevant'] and p['accessible']:
                lmic_papers.append((name, p))

    print(f"\n2. LMIC DEPLOYMENT (COMPLETE REWRITE):")
    print(f"   Found {len(lmic_papers)} accessible papers")
    for i, (csv_name, p) in enumerate(lmic_papers[:15], 1):
        print(f"   {i}. [{csv_name}] {p['title'][:70]} ({p['year']})")

    # Dataset priority
    dataset_papers = []
    for name, papers in all_papers.items():
        for p in papers:
            if p['dataset_relevant'] and p['accessible']:
                dataset_papers.append((name, p))

    print(f"\n3. DATASETS (TABLE CITATIONS):")
    print(f"   Found {len(dataset_papers)} accessible papers")
    for i, (csv_name, p) in enumerate(dataset_papers[:20], 1):
        print(f"   {i}. [{csv_name}] {p['title'][:70]} ({p['year']})")

if __name__ == '__main__':
    main()
