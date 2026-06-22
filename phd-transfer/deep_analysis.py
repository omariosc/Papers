#!/usr/bin/env python3
"""
Deep analysis script for extracting detailed information from priority papers
"""

import csv
import re
from pathlib import Path
from collections import defaultdict

def parse_bibtex_from_row(row):
    """Generate BibTeX entry from CSV row"""
    key = row.get('Key', '').strip()
    item_type = row.get('Item Type', 'article').lower()

    # Map Zotero item types to BibTeX types
    type_map = {
        'journalarticle': 'article',
        'conferencepaper': 'inproceedings',
        'book': 'book',
        'booksection': 'incollection',
        'webpage': 'misc',
        'preprint': 'article',
    }
    bibtex_type = type_map.get(item_type.replace(' ', ''), 'article')

    # Extract authors (format: Last1, First1; Last2, First2)
    authors_raw = row.get('Author', '')
    if authors_raw:
        # Split by semicolon
        author_list = [a.strip() for a in authors_raw.split(';')]
        # Format: "Last1, First1 and Last2, First2"
        authors = ' and '.join(author_list[:3])  # Limit to first 3 authors
        if len(author_list) > 3:
            authors += ' and others'
    else:
        authors = 'Anonymous'

    # Generate citation key (firstauthor_year)
    first_author_last = authors.split(',')[0].lower().replace(' ', '')
    year = row.get('Publication Year', '').strip()
    title_words = row.get('Title', '').lower().split()[:2]
    title_key = '_'.join(w for w in title_words if len(w) > 3)[:10]

    if not key:
        key = f"{first_author_last}_{title_key}_{year}".replace(' ', '_')

    # Build BibTeX entry
    bibtex = f"@{bibtex_type}{{{key},\n"

    # Required and optional fields
    fields = {
        'author': authors,
        'title': row.get('Title', ''),
        'year': year,
        'journal': row.get('Publication Title', ''),
        'volume': row.get('Volume', ''),
        'number': row.get('Issue', ''),
        'pages': row.get('Pages', ''),
        'doi': row.get('DOI', ''),
        'url': row.get('Url', ''),
        'publisher': row.get('Publisher', ''),
        'booktitle': row.get('Publication Title', '') if bibtex_type == 'inproceedings' else '',
        'abstract': row.get('Abstract Note', '')[:500] if row.get('Abstract Note') else '',
    }

    for field, value in fields.items():
        if value:
            bibtex += f"  {field} = {{{value}}},\n"

    bibtex += "}\n"

    return key, bibtex

def extract_key_findings(abstract, title):
    """Extract key statistics and findings from abstract"""
    text = f"{title}. {abstract}".lower()

    findings = {
        'accuracies': [],
        'datasets': [],
        'methods': [],
        'metrics': [],
    }

    # Extract accuracy/performance numbers
    accuracy_patterns = [
        r'(\d+\.?\d*)\s*%\s*(accuracy|precision|recall|f1|iou|map)',
        r'(accuracy|precision|recall)\s*of\s*(\d+\.?\d*)\s*%',
        r'(\d+\.?\d*)\s*(mm|ms|fps)',
    ]
    for pattern in accuracy_patterns:
        matches = re.findall(pattern, text)
        findings['accuracies'].extend(matches)

    # Extract common dataset names
    dataset_names = ['jigsaws', 'cholec80', 'm2cai', 'heichole', 'endovis', 'misaw', 'petraw',
                    'cataract', 'rarp', 'cholect', 'sarrarp', 'atlas']
    for ds in dataset_names:
        if ds in text:
            findings['datasets'].append(ds.upper())

    # Extract methods
    method_keywords = ['cnn', 'lstm', 'transformer', 'yolo', 'u-net', 'resnet', 'vit',
                      'attention', 'rcnn', 'detr', 'segmentation', 'classification']
    for method in method_keywords:
        if method in text:
            findings['methods'].append(method.upper())

    # Extract metrics
    metric_keywords = ['osats', 'gears', 'fps', 'latency', 'iou', 'dice', 'map', 'accuracy']
    for metric in metric_keywords:
        if metric in text:
            findings['metrics'].append(metric.upper())

    return findings

def analyze_skill_assessment_papers(all_papers):
    """Deep analysis of skill assessment papers"""
    skill_papers = []

    for csv_name, papers in all_papers.items():
        for p in papers:
            text = f"{p['title']} {p['abstract']}".lower()
            if p['skill_relevant'] and p['accessible']:
                findings = extract_key_findings(p['abstract'], p['title'])
                p['findings'] = findings
                p['csv_source'] = csv_name
                skill_papers.append(p)

    # Sort by year (most recent first)
    skill_papers.sort(key=lambda x: x.get('year', '0'), reverse=True)

    return skill_papers[:25]  # Top 25

def analyze_dataset_papers(all_papers):
    """Deep analysis of dataset papers"""
    dataset_papers = []

    for csv_name, papers in all_papers.items():
        for p in papers:
            if p['dataset_relevant'] and p['accessible']:
                findings = extract_key_findings(p['abstract'], p['title'])
                p['findings'] = findings
                p['csv_source'] = csv_name
                dataset_papers.append(p)

    dataset_papers.sort(key=lambda x: x.get('year', '0'), reverse=True)

    return dataset_papers[:25]

def analyze_lmic_papers(all_papers):
    """Deep analysis of LMIC-relevant papers"""
    lmic_papers = []

    for csv_name, papers in all_papers.items():
        for p in papers:
            if p['lmic_relevant'] and p['accessible']:
                findings = extract_key_findings(p['abstract'], p['title'])
                p['findings'] = findings
                p['csv_source'] = csv_name
                lmic_papers.append(p)

    lmic_papers.sort(key=lambda x: x.get('year', '0'), reverse=True)

    return lmic_papers[:20]

def generate_latex_table(papers, table_type='skill'):
    """Generate LaTeX table for papers"""
    if table_type == 'skill':
        header = r"""\begin{table}[h]
\centering
\caption{\textbf{Automated Surgical Skill Assessment Systems.} Comparison of deep learning approaches for surgical skill evaluation.}
\label{tab:skill-assessment-systems}
\begin{tabular}{p{3cm}p{2.5cm}p{1.5cm}p{3cm}p{2cm}}
\toprule
\textbf{System/Method} & \textbf{Dataset} & \textbf{Accuracy} & \textbf{Architecture} & \textbf{Reference} \\
\midrule
"""
    elif table_type == 'dataset':
        header = r"""\begin{table}[h]
\centering
\caption{\textbf{Public Surgical Datasets.} Key characteristics of openly available surgical datasets for computer-assisted interventions.}
\label{tab:surgical-datasets}
\begin{tabular}{p{3cm}p{1.5cm}p{1.5cm}p{2cm}p{2cm}p{2.5cm}}
\toprule
\textbf{Dataset} & \textbf{Year} & \textbf{Size} & \textbf{Tasks} & \textbf{Annotations} & \textbf{Reference} \\
\midrule
"""
    else:
        return ""

    rows = []
    for i, p in enumerate(papers[:10], 1):  # Limit to 10 rows
        if table_type == 'skill':
            methods = ', '.join(p['findings']['methods'][:2]) if p['findings']['methods'] else 'CNN'
            datasets = ', '.join(set(p['findings']['datasets']))[:20] if p['findings']['datasets'] else 'Custom'
            acc = p['findings']['accuracies'][0] if p['findings']['accuracies'] else 'N/A'

            first_author = p['author'].split(';')[0].split(',')[0] if p['author'] else 'Unknown'
            cite_key = p['key'] or f"{first_author.lower()}_{p['year']}"

            row = f"{first_author} et al. & {datasets} & {acc} & {methods} & \\citep{{{cite_key}}} \\\\"
            rows.append(row)

    footer = r"""\bottomrule
\end{tabular}
\end{table}
"""

    return header + '\n'.join(rows) + '\n' + footer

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

    # Load all papers
    all_papers = {}
    bibtex_entries = {}

    for name, path in csv_files.items():
        if path.exists():
            papers = []
            with open(path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    paper = {
                        'key': row.get('Key', ''),
                        'title': row.get('Title', ''),
                        'author': row.get('Author', ''),
                        'year': row.get('Publication Year', ''),
                        'doi': row.get('DOI', ''),
                        'abstract': row.get('Abstract Note', '')[:800],
                        'file': row.get('File Attachments', ''),
                        'url': row.get('Url', ''),
                        'type': row.get('Item Type', ''),
                        'journal': row.get('Publication Title', ''),
                    }

                    # Check relevance
                    text = f"{paper['title']} {paper['abstract']}".lower()
                    paper['skill_relevant'] = any(kw in text for kw in ['skill assessment', 'skill evaluation',
                                                                         'surgical skill', 'proficiency', 'osats', 'gears'])
                    paper['dataset_relevant'] = any(kw in text for kw in ['dataset', 'jigsaws', 'cholec80',
                                                                           'benchmark', 'public data'])
                    paper['lmic_relevant'] = any(kw in text for kw in ['lmic', 'resource-constrained', 'edge',
                                                                        'quantization', 'optimization', 'deployment'])
                    paper['accessible'] = bool(paper['file'] or paper['url'])

                    papers.append(paper)

                    # Generate BibTeX
                    if paper['accessible']:
                        cite_key, bibtex = parse_bibtex_from_row(row)
                        bibtex_entries[cite_key] = bibtex

            all_papers[name] = papers

    # Perform deep analyses
    print("=" * 80)
    print("DEEP ANALYSIS: SKILL ASSESSMENT (TOP 25 PAPERS)")
    print("=" * 80)
    skill_papers = analyze_skill_assessment_papers(all_papers)

    for i, p in enumerate(skill_papers, 1):
        print(f"\n{i}. {p['title'][:75]}")
        print(f"   Author: {p['author'][:50]} ({p['year']})")
        print(f"   Source: [{p['csv_source']}]")
        print(f"   Datasets: {', '.join(set(p['findings']['datasets']))[:50] or 'N/A'}")
        print(f"   Methods: {', '.join(set(p['findings']['methods']))[:50] or 'N/A'}")
        print(f"   Metrics: {', '.join(set(p['findings']['metrics']))[:50] or 'N/A'}")
        print(f"   Accuracies: {p['findings']['accuracies'][:3] or 'N/A'}")
        print(f"   File: {'✓' if p['file'] else '✗'} | URL: {'✓' if p['url'] else '✗'}")
        if i == 25:
            break

    print(f"\n\n{'=' * 80}")
    print("DEEP ANALYSIS: DATASETS (TOP 25 PAPERS)")
    print("=" * 80)
    dataset_papers = analyze_dataset_papers(all_papers)

    for i, p in enumerate(dataset_papers, 1):
        print(f"\n{i}. {p['title'][:75]}")
        print(f"   Author: {p['author'][:50]} ({p['year']})")
        print(f"   Source: [{p['csv_source']}]")
        print(f"   Datasets: {', '.join(set(p['findings']['datasets']))[:50] or 'N/A'}")
        print(f"   File: {'✓' if p['file'] else '✗'} | URL: {'✓' if p['url'] else '✗'}")
        if i == 25:
            break

    print(f"\n\n{'=' * 80}")
    print("DEEP ANALYSIS: LMIC DEPLOYMENT (TOP 20 PAPERS)")
    print("=" * 80)
    lmic_papers = analyze_lmic_papers(all_papers)

    for i, p in enumerate(lmic_papers, 1):
        print(f"\n{i}. {p['title'][:75]}")
        print(f"   Author: {p['author'][:50]} ({p['year']})")
        print(f"   Source: [{p['csv_source']}]")
        print(f"   Methods: {', '.join(set(p['findings']['methods']))[:50] or 'N/A'}")
        print(f"   File: {'✓' if p['file'] else '✗'} | URL: {'✓' if p['url'] else '✗'}")
        if i == 20:
            break

    # Save BibTeX entries
    output_dir = Path('/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Thesis')
    bibtex_file = output_dir / 'extracted_references.bib'

    with open(bibtex_file, 'w', encoding='utf-8') as f:
        f.write("% Extracted BibTeX entries from literature CSVs\n")
        f.write("% Generated automatically - review before adding to references.bib\n\n")
        for cite_key, bibtex in sorted(bibtex_entries.items())[:40]:  # Top 40
            f.write(bibtex + "\n")

    print(f"\n\n{'=' * 80}")
    print(f"BibTeX entries saved to: {bibtex_file}")
    print(f"Total entries: {len(bibtex_entries)}")
    print("=" * 80)

if __name__ == '__main__':
    main()
