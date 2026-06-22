# ALSGBI 2025 - Systematic Review Project

## Comparing Adult/General Surgeons with Pediatric Surgeons: A Systematic Review

This repository contains data and code for a systematic review comparing outcomes between adult/general surgeons and pediatric surgeons when operating on pediatric patients.

## Project Structure

```
ALSGBI 2025/
├── src/                    # Source code
│   ├── screener.py        # Main unified OOP screening system
│   ├── fastscreen.py      # Fast rule-based screening
│   └── quickscreen.py     # Quick screening with Claude timeout handling
├── data/                   # Data files organized by type
│   ├── csv/               # CSV files (exclusion lists, statistics)
│   ├── ris/               # RIS files (bibliographic data)
│   │   ├── Zotero/        # Zotero database exports
│   │   ├── Google Scholar/ # Google Scholar exports
│   │   └── Extra/         # Manually added papers
│   ├── pdf/               # PDF full-text articles
│   └── txt/               # Text files (statistics, logs)
├── docs/                   # Documentation
│   ├── SCREENING.md       # Screening criteria and tags
│   ├── DATA_EXTRACTION.md # Data extraction protocol
│   ├── DATA_SYNTHESIS.md  # Data synthesis methods
│   ├── QUALITY_ASSESSMENT.md # Quality assessment tools
│   └── 69/                # Conference materials
│       └── POSTER.md      # ALSGBI 2025 poster content
├── CLAUDE.md              # Claude AI preferences for this project
└── README.md              # This file
```

## Directory Contents

### 📁 **src/** - Source Code
- `screener.py` - Main unified OOP screening system with Claude integration
- `fastscreen.py` - Fast rule-based screening for batch processing
- `quickscreen.py` - Quick screening with timeout handling

## Screening Statistics (Updated 2025-09-02)

### Summary

| Source | Total | Included | Excluded | Inclusion Rate |
|--------|-------|----------|----------|----------------|
| Zotero | 68 | 12 | 56 | 17.6% |
| Google Scholar | 68 | 2 | 66 | 2.9% |
| Extra | 13 | 3 | 10 | 23.1% |
| **Combined** | **149** | **17** | **132** | **11.4%** |
| **After deduplication** | - | **15** | - | - |

### Exclusion Breakdown

Most common exclusion reasons:
- `11_Exclude_NoFT`: No full text available (57 papers - Google Scholar)
- `2_Exclude_SC`: Single specialty/no comparison (46 papers)
- `6_Exclude_NR`: Not relevant to research question (27 papers)
- `8_Exclude_Date`: Outside 2020-2025 date range (10 papers - Extra only)
- `3_Exclude_TR`: Trainees/residents only (7 papers)

### 📁 **data/** - All Data Files

#### 📊 **data/csv/** - CSV Files
- `google-scholar-exclude.csv` - Google Scholar exclusions
- `google-scholar.csv` - Google Scholar results
- `zotero-exclude.csv` - Zotero exclusions
- `zotero-updated-exclude.csv` - Updated Zotero exclusions

#### 📚 **data/ris/** - RIS Bibliography Files
- Database exports: `cochrane.ris`, `ovid-embase.ris`, `ovid-medline.ris`, `pubmed.ris`, `scopus.ris`, `web-of-science.ris`
- Google Scholar: `google-scholar.ris`, `google-scholar (screened).ris`
- Zotero: `zotero (screened).ris`, `zotero-updated (screened).ris`
- Test file: `test_entries.ris`
- **zotero-a/** - Original Zotero export directory containing `zotero-a.ris`

#### 📄 **data/txt/** - Text Files
- `google-scholar.txt` - Google Scholar data
- `screening_statistics.txt` - Screening statistics
- `screening-updated_statistics.txt` - Updated screening statistics

### 📖 **docs/** - Documentation
- `SCREENING.md` - Screening criteria and methodology
- `DATA_EXTRACTION.md` - Data extraction protocol
- `DATA_SYNTHESIS.md` - Data synthesis approach
- `QUALITY_ASSESSMENT.md` - Quality assessment framework

### 🎯 **presentations/** - PowerPoint Files
- Scoping review presentation on surgeon outcomes
- Global surgical training pathways review

## Using the Screening Tool

The unified screening tool (`src/screening.py`) provides multiple screening modes and options.

### Basic Usage

```bash
# Default strict screening (requires BOTH adult and pediatric surgeons)
python3 src/screening.py data/ris/zotero-a.ris

# Inclusive screening mode
python3 src/screening.py data/ris/zotero-a.ris --mode inclusive

# Manual screening with user prompts
python3 src/screening.py data/ris/zotero-a.ris --mode manual

# Add prefix to output files
python3 src/screening.py data/ris/zotero-a.ris --prefix final-

# Custom year range
python3 src/screening.py data/ris/zotero-a.ris --year-start 2018 --year-end 2023
```

### Output Files

The script automatically organizes output files:
- **Included entries**: `data/ris/[prefix]screened.ris`
- **Excluded entries**: `data/csv/[prefix]excluded.csv`
- **Statistics**: `data/txt/[prefix]statistics.txt`

### Screening Modes

1. **strict** (default): Papers MUST discuss BOTH adult/general AND pediatric surgeons
2. **inclusive**: More lenient criteria, includes potential comparisons
3. **manual**: Interactive screening with user decisions
4. **claude**: Automated screening using Claude AI

### Command-Line Options

```
--mode, -m          Screening mode (strict/inclusive/manual/claude)
--prefix, -p        Prefix for output files
--output-dir, -o    Output directory (default: current)
--year-start        Start year for inclusion (default: 2020)
--year-end          End year for inclusion (default: 2025)
--min-patients      Minimum patients for case studies (default: 20)
--no-progress       Suppress progress output
--verbose, -v       Enable verbose logging
--help, -h          Show help message
```

## Data Files

### RIS Files (data/ris/)
- Database exports from various sources (PubMed, Scopus, etc.)
- Screened results with included papers only
- Test files for script development

### CSV Files (data/csv/)
- Exclusion lists with reasons for each excluded paper
- Google Scholar results

### Text Files (data/txt/)
- Screening statistics and reports
- Log files

### Documentation (docs/)
- Screening criteria and methodology
- Data extraction templates
- Quality assessment frameworks
- Synthesis protocols

## Workflow

1. **Import**: Place new RIS files in `data/ris/`
2. **Screen**: Run `python3 src/screening.py data/ris/[file].ris`
3. **Review**: Check statistics in `data/txt/`
4. **Extract**: Use screened RIS for full-text review
5. **Document**: Update docs/ with methodology changes

## Requirements

- Python 3.7+
- Claude CLI (for automated screening mode)
- Standard Python libraries (json, csv, pathlib, etc.)

## Key Organization Benefits

- ✅ **Easy Navigation**: Find files quickly by type
- ✅ **Version Control Friendly**: Clear structure for Git
- ✅ **Scalable**: Easy to add new data sources
- ✅ **Professional**: Standard project organization
- ✅ **Automated**: Script handles directory creation

## Citation

If using this screening tool, please cite:
[Your citation information here]

## Contact

[Your contact information]