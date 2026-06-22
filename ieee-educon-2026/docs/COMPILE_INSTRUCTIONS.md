# Paper Compilation Instructions

## Quick Start

**Status:** Paper is ready for compilation after you save the workshop photo.

---

## Step 1: Save Workshop Photo

Before compiling, save the workshop photo from the conversation as:
- **Filename:** `workshop1_photo.pdf` (preferred) or `workshop1_photo.jpg`
- **Location:** `figures/` directory
- **Full path:** `figures/workshop1_photo.pdf` or `figures/workshop1_photo.jpg`
- **Requirements:**
  - Minimum 300 DPI (600 DPI preferred)
  - Test in grayscale to ensure visibility

---

## Step 2: Compile the Paper

Open Terminal and navigate to the project directory:

```bash
cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE EDUCON 2026"
```

Run the full compilation sequence:

```bash
pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

**Why four commands?**
1. First `pdflatex`: Initial compilation, generates .aux file
2. `bibtex`: Processes references from references.bib
3. Second `pdflatex`: Incorporates bibliography
4. Third `pdflatex`: Resolves all cross-references and citations

---

## Step 3: Review the PDF

Open the generated PDF:

```bash
open conference_101719.pdf
```

**Check:**
- [ ] All 5 figures appear correctly
- [ ] All 3 tables are properly formatted
- [ ] Workshop photo displays clearly (grayscale compatible)
- [ ] Bibliography entry appears
- [ ] Page count (typical IEEE: 4-6 pages, full papers up to 8)
- [ ] No orphan/widow lines
- [ ] Figures placed near their text references

---

## Expected Output Files

After successful compilation:
- `conference_101719.pdf` - Your final paper (6-8 pages expected)
- `conference_101719.aux` - Auxiliary file (cross-references)
- `conference_101719.bbl` - Bibliography file
- `conference_101719.blg` - Bibliography log
- `conference_101719.log` - Compilation log

---

## Troubleshooting

### Error: File `workshop1_photo' not found

**Solution:** Save the workshop photo as `workshop1_photo.pdf` or `.jpg` in the project directory.

### Error: Package url not found

**Solution:** Already included in preamble (line 31). If error persists, install TeX Live packages.

### Error: Missing figure files

**Check that these files exist:**
- `figure1_attendance.pdf`
- `figure2_disciplines.pdf`
- `figure3_satisfaction.pdf`
- `figure4_interests.pdf`

### Error: Missing table files

**Check that these files exist:**
- `table1_logistics.tex`
- `table2_backgrounds.tex`
- `table3_feedback.tex`

### Warning: Citation undefined

**Run bibtex step:** Ensure you ran `bibtex conference_101719` and then `pdflatex` twice more.

### Warning: Reference undefined

**Run pdflatex again:** Cross-references require multiple passes to resolve.

---

## Quick Check Commands

**List all required files:**
```bash
ls -lh conference_101719.tex references.bib IEEEtran.cls figure*.pdf table*.tex workshop1_photo.*
```

**Check LaTeX installation:**
```bash
pdflatex --version
bibtex --version
```

**View compilation log errors only:**
```bash
grep -i "error" conference_101719.log
```

---

## After Successful Compilation

1. **Verify page count** - Must meet IEEE EDUCON 2026 requirements
2. **Proofread entire PDF** - Check for typos, formatting issues
3. **Test print in grayscale** - Ensure all figures/photos are visible
4. **Share with co-authors** (if applicable) for review
5. **Prepare submission materials** - Check IEEE EDUCON 2026 requirements

---

## Optional: Continuous Compilation

If using VS Code with LaTeX Workshop extension:
- Save `conference_101719.tex`
- PDF auto-compiles on save
- View PDF in side panel

If using Overleaf:
- Upload all files to Overleaf project
- Select compiler: pdfLaTeX
- Bibliography processor: BibTeX
- Auto-compilation on save

---

## Known Placeholders (Optional to Address)

1. **Background section** - Three subsections have `[Content about...]` placeholders
   - Can remain empty (methodology-focused paper) OR expand with literature
2. **Fifth project discipline** - Line 136 shows `[discipline to be confirmed]`
   - Can remove or replace when identified

---

## File Checklist

**Required files (already present):**
- [x] `conference_101719.tex` (234 lines, reviewed)
- [x] `references.bib`
- [x] `IEEEtran.cls`
- [x] `figure1_attendance.pdf`
- [x] `figure2_disciplines.pdf`
- [x] `figure3_satisfaction.pdf`
- [x] `figure4_interests.pdf`
- [x] `table1_logistics.tex`
- [x] `table2_backgrounds.tex`
- [x] `table3_feedback.tex`

**Required action:**
- [ ] `workshop1_photo.pdf` or `.jpg` - **USER MUST SAVE**

---

## Estimated Compilation Time

- First run: ~5-10 seconds
- Subsequent runs: ~3-5 seconds each
- **Total:** Under 30 seconds for full sequence

---

## Success Indicators

You'll know compilation succeeded when:
- ✅ No errors in terminal output
- ✅ `conference_101719.pdf` file created/updated
- ✅ File size approximately 1-3 MB (with images)
- ✅ PDF opens without errors
- ✅ All figures and tables visible

---

## Next Steps After Compilation

See `PAPER_REVIEW_REPORT.md` for:
- Post-compilation review checklist
- Quality verification steps
- Submission preparation guidance
- Known issues and recommendations

---

**Created:** November 15, 2025
**Purpose:** Quick reference for compiling the IEEE EDUCON 2026 paper
**Status:** Ready for use after workshop photo is saved
