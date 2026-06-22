# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This repository contains materials for an IEEE FIE 2026 conference submission about a hackathon outreach event ("Hack for Humanity"). The submission is a **Full Innovative Practice** paper documenting a student outreach hackathon organized by the AI Society at the University of Leeds.

## Key Components

### 1. Conference Paper (`conference.tex`)
Main LaTeX document using IEEEtran class. Paper is complete with all sections, 6 figures, 3 tables, and 20 references. Currently set to `\anonymoustrue` for double-blind review.

**Author:** Omar Choudhry (ORCID: 0000-0003-4434-3550)
**Affiliation:** School of Computer Science, University of Leeds

### 2. Feedback Analysis Pipeline (`feedback_results/`)
Complete data analysis pipeline for 77 student survey responses (82% response rate from 94 participants). Start with `feedback_results/EXECUTIVE_SUMMARY.md` for high-level overview.

**Analysis pipeline** (`feedback_results/scripts/`):
1. `01_data_cleaning.py` - Normalizes team names, schools, handles missing values → outputs `data/cleaned_feedback.csv`
2. `02_descriptive_stats.py` - Statistical analysis → `reports/descriptive_statistics.md`, `tables/*.csv`
3. `03_visualizations.py` - Plots (distributions, correlations, wordclouds) → `plots/`
4. `04_qualitative_analysis.py` - **Uses Claude API** for thematic analysis → `reports/qualitative_*.md`
5. `05_segmented_analysis.py` - By-school/by-team breakdowns → `reports/segmented_*.md`
6. `06_correlation_analysis.py` - Predictive factors → `reports/correlation_analysis.md`
7. `07_executive_summary.py` - Synthesizes findings → `EXECUTIVE_SUMMARY.md`
8. `08_statistical_tests.py` - Hypothesis testing → `reports/statistical_methodology.md`
9. `all_schools_satisfaction.py` - Cross-school comparison (standalone)

**Key statistics** (verified against statistical_methodology.md):
- 63.6% overall satisfaction (M=2.62, 95% CI [2.51, 2.74])
- 84.4% satisfied with group work, 88.3% reported better AI understanding
- 98.7% gained familiarity with hackathons
- 67.5% likely to apply for CS degrees; 39.0% for Leeds CS (95% CI [28.8%, 50.1%])
- Winners vs Others: Creative confidence d=0.99, p=0.003; AI understanding d=0.69, p=0.020
- AI understanding → Leeds CS application: r=0.279, p=0.014

**Important data notes:**
- "Lmas" in the data is a separate school, NOT Leeds Mathematics School (confirmed)
- Cohen's d values differ from raw mean differences (deltas): d=0.99 not 0.56; d=0.69 not 0.48

### 3. Paper Figures (`figures/` and `scripts/generate_figures_fie2026.py`)
6 IEEE-compliant PDF figures at 600 DPI with embedded Type 42 fonts:
- figure1: School distribution (horizontal bar)
- figure2: Session satisfaction (stacked horizontal bars)
- figure3: Learning outcomes (stacked horizontal bars)
- figure4: Application likelihood (stacked horizontal bars)
- figure5: Winners vs Others comparison (grouped bars with CIs)
- figure6: Predictors of Leeds CS application (correlation bars)

### 4. Paper Tables (`sections/`)
- `table1_agenda.tex` - Event schedule (double-column)
- `table2_statistics.tex` - Key descriptive statistics
- `table3_winners.tex` - Winners comparison with Cohen's d and p-values

### 5. Supporting Materials
- `GenAI4GC/` - Hackathon fact sheets (Agriculture, Climate, Health, QA Session)
- `Hack for Humanity - Student Feedback(1-77).xlsx` - Raw survey data (77 responses)
- `fie-full-wip-guidelines.md` - Submission guidelines
- `fie-2025-rubric.md` - Reviewer rubric (use `/evaluate-paper` skill to run against this)
- `structured_abstract.md` - Extended structured abstract

## Paper Writing Requirements

**Required sections** (Innovative Practice):
1. **Background** - Motivation/context in engineering/computing education
2. **Practice** - Innovative practice description, uniqueness, implementation rationale
3. **Connection to Literature** - Links to teaching/learning literature
4. **Evaluation** - Assessment methods, effectiveness data, outcomes
5. **Implications** - Takeaways for conference participants

**Structured abstract**: 300-400 words, first sentence MUST state "This full innovative practice paper..."

**Keywords**: Exactly 3 from http://taxonomy.engin.umich.edu/taxonomy/ (currently: P-12, Informal learning, Computer science)

**Ethics & AI Disclosure**: Required by rubric. Paper includes ethics statement (educational program evaluation) and AI disclosure (thematic coding assistance).

**Formatting:**
- 9 pages max (including references) for full papers
- IEEE conference template (IEEEtran)
- Double-anonymous review (no identifying info in anonymous mode)

## Running the Analysis Pipeline

```bash
cd "feedback_results/scripts"
uv run --with pandas,numpy,matplotlib,seaborn,scipy,wordcloud,anthropic python 01_data_cleaning.py
# ... etc for each script in order
```

## LaTeX Compilation (Docker)

```bash
cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE FIE 2026"
docker run --rm -v "$(pwd):/workdir" -w /workdir texlive/texlive:latest sh -c \
  "pdflatex -interaction=nonstopmode conference.tex && \
   pdflatex -interaction=nonstopmode conference.tex && \
   pdflatex -interaction=nonstopmode conference.tex"
```

**Verify font embedding:**
```bash
docker run --rm -v "$(pwd):/workdir" -w /workdir texlive/texlive:latest pdffonts conference.pdf
```

## Regenerating Figures

```bash
cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE FIE 2026/scripts"
uv run --with matplotlib,numpy generate_figures_fie2026.py
```

## Claude Skills

- `/evaluate-paper` - Critically evaluates paper against FIE rubric with scores and improvement suggestions
- `/improve-paper` - Applies targeted improvements to address specific concerns

## File Paths Note

This repository is located in OneDrive with spaces in the path. When using bash commands with file paths, always quote paths containing spaces.
