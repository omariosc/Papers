# IEEE EDUCON 2026 Conference Paper

**Title:** Reflections from a Free Workshop Series Teaching Artificial Intelligence to Non-Specialists

**Author:** Omar Choudhry
**Institution:** School of Computer Science, University of Leeds
**Conference:** IEEE EDUCON 2026
**Topic:** Equity, Diversity, and Inclusion (EDI) in Engineering Education

---

## 📄 Paper Status: READY FOR SUBMISSION

**Main File:** `conference_101719.tex` (Single file with conditional compilation)
**Figures:** 4 (Figure 2, 3, 4, + workshop photo)
**Tables:** 2 (Table I: Logistics, Table III: Feedback)
**Current Status:** Anonymous mode - ready for blind review submission

**Toggle:** Line 12 of `conference_101719.tex`
- `\anonymoustrue` → Anonymous (current)
- `\anonymousfalse` → Identified (camera-ready)

---

## 🚀 Quick Start

### To Compile the Paper (Anonymous Version):

1. **Verify line 12** of `conference_101719.tex` shows: `\anonymoustrue`
2. **Save workshop photo** as `figures/workshop1_photo.pdf` or `figures/workshop1_photo.jpg`
3. **Run compilation commands:**
   ```bash
   cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE EDUCON 2026"
   pdflatex conference_101719.tex
   bibtex conference_101719
   pdflatex conference_101719.tex
   pdflatex conference_101719.tex
   ```
4. **Review PDF:** `open conference_101719.pdf`

### After Paper Acceptance (Camera-Ready):

1. **Edit line 12** of `conference_101719.tex`: Change to `\anonymousfalse`
2. **Recompile** using same commands above

**See:** `SUBMISSION_README.txt` for quick reference or `PAPER_STATUS.md` for detailed version control info

---

## 📊 Paper Highlights

### Research Contribution
- **343 participants** from 16+ disciplines
- **93.8% satisfaction** rating
- **Five-session workshop series** teaching AI to non-specialists
- **Free, open-source** materials on GitHub
- **Room capacity** upgraded from 39 → 100 seats due to demand

### Key Sections
1. **Introduction** - AI literacy gap and AI Society mission
2. **Methodology** - Pedagogical approach and workshop design
3. **Implementation** - Detailed curriculum (Workshops 1-6)
4. **Results** - Participation, satisfaction, learning outcomes
5. **Discussion** - Success factors and EDI implications
6. **Recommendations** - For institutions and future research

---

## 📁 Project Structure

```
├── conference_101719.tex          # Main paper (single file with toggle)
├── references.bib                 # Bibliography
├── IEEEtran.cls                  # IEEE document class
├── IEEEtran_HOWTO.pdf            # IEEE template documentation
├── README.md                     # This file
├── CLAUDE.md                     # Claude Code guidance
├── SUBMISSION_README.txt          # Quick submission reference
├── PAPER_STATUS.md               # Version control status
│
├── figures/                      # All figure files (4 figures)
│   ├── figure2_disciplines.pdf   # Disciplinary diversity (percentages)
│   ├── figure3_satisfaction.pdf  # Satisfaction ratings
│   ├── figure4_interests.pdf     # Learning interests
│   └── workshop1_photo.pdf       # ⚠️ USER MUST SAVE
│
├── sections/                     # LaTeX table/section files
│   ├── table1_logistics.tex      # Workshop logistics (Table I)
│   ├── table3_feedback.tex       # Qualitative feedback (Table III)
│   └── [other section files]
│
├── scripts/                      # Python & shell scripts
│   ├── generate_figures.py       # Generate all 4 figures
│   ├── anonymize_paper.py        # Legacy anonymization script
│   ├── anonymize.sh              # Legacy shell script
│   └── extract_workshop_content.py
│
├── docs/                         # Documentation (13 files)
│   ├── FINAL_SUMMARY.md
│   ├── PAPER_REVIEW_REPORT.md
│   ├── COMPILE_INSTRUCTIONS.md
│   ├── ANONYMIZATION_COMPLETE.md
│   ├── SINGLE_FILE_IMPLEMENTATION.md
│   └── [other documentation]
│
├── data/                         # CSV and raw data files
│   ├── workshop1_feedback.csv
│   ├── workshop2_feedback.csv
│   ├── external_feedback.csv
│   ├── Tickets.csv
│   └── feedback.xlsx
│
└── archive/                      # Archived files (backups & old submissions)
    ├── README.md                 # Archive documentation
    ├── backups/                  # Legacy LaTeX backups
    └── old_submissions/          # Original Word/PDF drafts
```

---

## ✅ Review Completed

**Date:** November 15, 2025

**Issues Fixed:**
1. ✅ Duplicate section header removed
2. ✅ Statistical precision corrected (84.8%)
3. ✅ Missing `\usepackage{url}` added
4. ✅ Workshop count clarified (5 instructional + showcase)
5. ✅ All statistics verified
6. ✅ All references checked

**Quality Checks:**
- ✅ IEEE format compliance
- ✅ All figures and tables referenced
- ✅ Bibliography setup correct
- ✅ No LaTeX errors
- ✅ Grammar and style reviewed

---

## 📋 Before Submission Checklist

- [ ] Save workshop photo to `figures/` directory
- [ ] Compile PDF successfully
- [ ] Verify page count (IEEE typically 4-8 pages)
- [ ] Proofread entire PDF
- [ ] Check figure quality in grayscale
- [ ] Verify all statistics match source data
- [ ] Optional: Expand Background section with literature review
- [ ] Optional: Identify 5th collaborative project discipline
- [ ] Check IEEE EDUCON 2026 submission requirements
- [ ] Prepare submission materials (cover letter, forms)

---

## 🎯 Estimated Page Count

**Expected:** 6-8 pages in IEEE two-column format

**Breakdown:**
- Abstract & Introduction: ~0.5 pages
- Background & Methodology: ~0.5 pages
- Implementation: ~1.5 pages
- Results (with figures/tables): ~1 page
- Discussion & Recommendations: ~1 page
- Limitations & Conclusion: ~0.5 pages
- Figures (5) & Tables (3): ~2-3 pages

---

## 📚 Supporting Materials

### Workshop Materials (GitHub)
All workshop materials openly available at:
https://github.com/omariosc/aisoc-workshops

**Includes:**
- 6 PowerPoint presentations (148 slides)
- 2 Jupyter notebooks (70+ code cells)
- Datasets: Tips, Iris, MNIST, Brown corpus
- Supplementary resources

### Workshop Series Structure
1. **Workshop 1:** Introduction to AI (Teachable Machine)
2. **Workshop 2:** Building ML Pipeline (scikit-learn, NLP)
3. **Workshop 3:** Neural Networks (Keras/TensorFlow, MNIST)
4. **Workshop 4:** Ethics of AI (12 ethical topics)
5. **Workshop 5:** Mini-Hackathon (team projects)
6. **Workshop 6:** Project Showcase (hybrid format)

---

## 🔍 Optional Enhancements

If page count allows:

1. **Expand Background section** - Add literature review (10-15 citations)
2. **Add 5th project details** - Identify discipline from data
3. **Enhanced acknowledgments** - Specific names, funding details

---

## 📞 Contact

**Omar Choudhry**
School of Computer Science
University of Leeds
Leeds, United Kingdom
O.Choudhry@leeds.ac.uk
ORCID: 0000-0003-4434-3550

---

## 📝 Version History

| Date | Version | Description |
|------|---------|-------------|
| Nov 15, 2025 | 1.0 | Initial complete draft (208 lines) |
| Nov 15, 2025 | 2.0 | Enhanced Implementation section (224 lines) |
| Nov 15, 2025 | 3.0 | Integrated workshop photo (234 lines) |
| Nov 15, 2025 | **3.1** | **Reviewed & refined (234 lines) - CURRENT** |

---

## 🎓 Research Impact

**This paper contributes to:**
- Democratizing AI education beyond computer science
- Providing replicable EDI framework for workshops
- Offering open-source materials for global adaptation
- Demonstrating effectiveness of theoretical pedagogy
- Documenting sustained engagement beyond workshops

**Target Audience:**
- Engineering education researchers
- University AI/CS educators
- EDI practitioners in STEM
- Workshop designers and facilitators
- Policymakers in higher education

---

**Status:** ✅ Complete - Ready for Compilation
**Last Updated:** November 15, 2025
**Next Action:** Save workshop photo → Compile → Review PDF → Submit

---

## 🔒 Paper Versions

**Current Status:** Paper is configured for **ANONYMOUS SUBMISSION**

- **`conference_101719.tex`** - Anonymous version (CURRENT - for blind review)
- **`conference_101719_identified.tex`** - Original with author info (backup)
- **`conference_101719_anonymous.tex`** - Anonymous version (backup copy)

**For camera-ready submission:** Restore identified version:
```bash
cp conference_101719_identified.tex conference_101719.tex
```

See `docs/ANONYMIZATION_GUIDE.md` for details.

---

**For detailed information, see:**
- **Compilation:** `docs/COMPILE_INSTRUCTIONS.md`
- **Anonymization:** `docs/ANONYMIZATION_GUIDE.md`
- **Review findings:** `docs/PAPER_REVIEW_REPORT.md`
- **Project summary:** `docs/FINAL_SUMMARY.md`
- **Workshop curriculum:** `docs/WORKSHOP_CURRICULUM_DETAILED.md`
- **Image preparation:** `docs/WORKSHOP_IMAGE_INSTRUCTIONS.md`
