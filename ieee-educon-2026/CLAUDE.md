# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is an IEEE EDUCON 2026 conference paper submission repository documenting a free workshop series teaching Artificial Intelligence to non-specialist university students at the University of Leeds. The paper focuses on Equity, Diversity, and Inclusion (EDI) in Engineering Education.

## Project Structure

The repository is organized into focused directories:

```
├── conference_101719.tex          # Main paper (234 lines, reviewed & refined)
├── references.bib                 # Bibliography
├── IEEEtran.cls                  # IEEE document class
├── README.md                     # Quick start guide
├── CLAUDE.md                     # This file
│
├── figures/                      # All figure files
│   ├── figure1_attendance.pdf    # Workshop attendance distribution
│   ├── figure2_disciplines.pdf   # Participant disciplines
│   ├── figure3_satisfaction.pdf  # Satisfaction ratings (with percentages)
│   ├── figure4_interests.pdf     # Learning interests
│   └── workshop1_photo.pdf       # Workshop photo (user must save)
│
├── sections/                     # LaTeX table/section files
│   ├── table1_logistics.tex      # Workshop series structure
│   ├── table2_backgrounds.tex    # Participant backgrounds
│   ├── table3_feedback.tex       # Qualitative feedback themes
│   ├── implementation_section_enhanced.tex
│   ├── add_workshop_image.tex
│   └── paper_content.tex
│
├── scripts/                      # Python analysis scripts
│   ├── generate_figures.py       # Generate all 4 IEEE-compliant figures
│   └── extract_workshop_content.py  # Extract content from PowerPoints
│
├── docs/                         # All documentation (13 files)
│   ├── FINAL_SUMMARY.md          # Complete project summary
│   ├── PAPER_REVIEW_REPORT.md    # Comprehensive review with fixes
│   ├── COMPILE_INSTRUCTIONS.md   # Step-by-step compilation guide
│   ├── WORKSHOP_IMAGE_INSTRUCTIONS.md
│   ├── plan.md (1,513 lines)     # Original project plan
│   ├── WORKSHOP_CURRICULUM_DETAILED.md (400+ lines)
│   └── ...more documentation
│
└── data/                         # CSV and raw data files
    ├── workshop1_feedback.csv    # 16 responses, 10 columns
    ├── workshop2_feedback.csv    # 4 responses, 8 columns
    ├── external_feedback.csv     # 5 external attendees
    ├── Tickets.csv               # 343 registrations
    ├── feedback.xlsx             # Original feedback file
    └── workshops_content.json    # Structured workshop content
```

**Important:** All paths in `conference_101719.tex` use relative paths:
- Figures: `\includegraphics{figures/figure1_attendance}`
- Tables: `\input{sections/table1_logistics}`

## LaTeX Compilation

This document uses the IEEEtran document class for IEEE conference proceedings.

**Compile the document:**
```bash
pdflatex conference_101719.tex
```

For bibliography support (when references are added):
```bash
pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

## Key Content Elements

### Paper Focus
The paper examines a 5-session workshop series designed to democratize AI education:
1. Introduction to AI
2. Building a Machine Learning Pipeline
3. Neural Networks
4. Ethics of AI
5. AI-Themed Hackathon

### Key Findings (from abstract comments)
- 343 registered participants from 16 disciplines (law, medicine, humanities, engineering, etc.)
- 93.8% satisfaction rating (4-5 on 5-point scale)
- Focus on removing financial barriers and inclusive pedagogy
- Workshop materials openly available on GitHub

### IEEE Conference Requirements
- Paper must be under specified page limits
- No symbols, special characters, footnotes, or math in title/abstract
- Template guidance text (in red) must be removed before submission
- Use IEEEtran.cls for formatting
- Number citations consecutively within brackets

## Paper Status

**Complete and Reviewed:** The paper (234 lines) has been fully drafted, reviewed, and refined.

**What's Done:**
- All sections written (Introduction through Conclusion)
- 5 figures integrated (4 generated + 1 workshop photo)
- 3 tables included
- Implementation section enhanced with detailed curriculum
- Bibliography setup complete
- 6 critical fixes applied (duplicate headers, statistical precision, etc.)
- IEEE format compliance verified

**Remaining Actions:**
- User must save workshop photo to `figures/workshop1_photo.pdf`
- Compile PDF and verify page count
- Optional: Expand Background section with literature review
- Optional: Identify 5th collaborative project discipline

See `docs/PAPER_REVIEW_REPORT.md` for complete review findings.
