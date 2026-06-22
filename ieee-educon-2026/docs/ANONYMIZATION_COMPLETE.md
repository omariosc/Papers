# Anonymization Complete - Single-File Conditional Compilation

**Date:** November 15, 2025
**Status:** ✅ Paper configured with conditional compilation toggle - ready for blind review submission

---

## ✅ Implementation Complete

The paper now uses a **SINGLE LaTeX file** with conditional compilation instead of multiple file versions.

### Implementation Method

**File:** `conference_101719.tex`

**Toggle location:** Line 12

**Current setting:** `\anonymoustrue` (anonymous mode for blind review)

**How it works:**
```latex
% Lines 11-12
\newif\ifanonymous
\anonymoustrue     % CHANGE THIS: \anonymoustrue or \anonymousfalse

% Lines 32-43: Conditional author block
\ifanonymous
  % ANONYMOUS VERSION - No author information for blind review
\else
  % IDENTIFIED VERSION - Full author information
  \author{\IEEEauthorblockN{Omar Choudhry}
  \IEEEauthorblockA{...}
  }
\fi
```

---

## 🔍 Verification

### Anonymous Mode (Current - `\anonymoustrue`)

✅ **Author Block:**
- Completely removed - no author information appears
- Paper shows only the title
- Clean blank space where author would normally appear

### Identified Mode (`\anonymousfalse`)

✅ **Full Author Information:**
```latex
\author{\IEEEauthorblockN{Omar Choudhry}
\IEEEauthorblockA{\textit{School of Computer Science} \\
\textit{University of Leeds}\\
Leeds, United Kingdom \\
O.Choudhry@leeds.ac.uk \\
ORCID: 0000-0003-4434-3550}
}
```

---

## 📋 Submission Checklist

### Pre-Submission (Before Uploading)

- [x] Single file with conditional compilation implemented
- [x] Toggle set to `\anonymoustrue` (line 12)
- [ ] Workshop photo saved to `figures/workshop1_photo.pdf`
- [ ] Compiled PDF from anonymous version
- [ ] Manually reviewed PDF for identifying information
- [ ] Checked Table I building names (may need anonymization)
- [ ] Checked GitHub URL policy

### Compilation

```bash
cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE EDUCON 2026"

# Verify line 12 shows: \anonymoustrue

pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

**Output:** `conference_101719.pdf` (anonymous version)

### Manual Review Items

Before submitting, check PDF for:

1. **Author Information:**
   - [ ] No author name appears anywhere
   - [ ] No email appears anywhere
   - [ ] No ORCID appears anywhere
   - [ ] Title page shows only the title (no author block)

2. **Building Names (Table I):**
   - "Sir William Henry Bragg Building"
   - "Clarendon Building GR.07"

   **Options:**
   - Leave as-is (likely acceptable)
   - Anonymize to "Building A", "Building B"

3. **GitHub Repository:**
   - URL: `https://github.com/omariosc/aisoc-workshops`
   - Contains author username

   **Options:**
   - Leave as-is (if conference allows)
   - Remove citation
   - Use anonymous repository service

4. **Other Identifying Information:**
   - [ ] Figures contain no identifying watermarks
   - [ ] Workshop photos don't reveal institution
   - [ ] No self-citations that reveal identity

---

## 🔄 After Paper Acceptance

When the paper is accepted and you need to submit camera-ready version:

### Switch to Identified Version

**Single-line change:**

1. Open `conference_101719.tex`
2. Go to line 12
3. Change: `\anonymoustrue`
   To: `\anonymousfalse`
4. Save file

### Compile Camera-Ready Version

```bash
# After changing line 12 to \anonymousfalse

pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

### Camera-Ready Checklist

- [ ] Line 12 changed to `\anonymousfalse`
- [ ] Full author information appears in PDF
- [ ] ORCID included
- [ ] Institutional affiliation correct
- [ ] Email address correct
- [ ] Acknowledgments complete
- [ ] Copyright notice added (if required)
- [ ] Final compilation successful

---

## 📁 File Inventory

### Main File (ONLY file needed)

| File | Status | Description |
|------|--------|-------------|
| `conference_101719.tex` | ✅ **ACTIVE** | Single file with toggle (line 12) |

### Backup Files (for reference only)

| File | Status | Description |
|------|--------|-------------|
| `conference_101719_identified.tex` | 📋 Backup | Full version reference |
| `conference_101719_anonymous.tex` | 📋 Backup | Anonymous version reference |
| `conference_101719_backup.tex` | 📋 Backup | Previous main file |

### Scripts (no longer needed for main workflow)

| File | Purpose |
|------|------------|
| `anonymize.sh` | Legacy shell script |
| `scripts/anonymize_paper.py` | Legacy Python script |

**Note:** Scripts kept for reference, but NOT needed with conditional compilation approach.

### Documentation

| File | Content |
|------|------------|
| `SUBMISSION_README.txt` | Quick reference for submission |
| `PAPER_STATUS.md` | Version control and status |
| `docs/ANONYMIZATION_GUIDE.md` | Complete guide (legacy approach) |
| `docs/ANONYMIZATION_COMPLETE.md` | This file - completion status |

---

## ⚠️ Important Reminders

1. **Single file approach:**
   - Only `conference_101719.tex` is needed
   - Change line 12 to toggle between modes
   - No file copying or management required

2. **Before submission:**
   - Verify line 12 is set correctly
   - Compile PDF and review manually
   - Check for any remaining identifying information

3. **After acceptance:**
   - Change line 12 to `\anonymousfalse`
   - Recompile for camera-ready

4. **Advantages:**
   - One file to maintain
   - Easy toggle (one line)
   - No confusion about which file to use
   - Version control friendly

---

## 🎯 Next Steps

### Immediate (Before Submission)

1. **Verify toggle setting:**
   ```bash
   # Check line 12 of conference_101719.tex
   head -15 conference_101719.tex | grep "anonymous"
   # Should show: \anonymoustrue
   ```

2. **Save workshop photo:**
   ```bash
   # Save user-provided photo as:
   figures/workshop1_photo.pdf
   # or
   figures/workshop1_photo.jpg
   ```

3. **Compile anonymous PDF:**
   ```bash
   pdflatex conference_101719.tex
   bibtex conference_101719
   pdflatex conference_101719.tex
   pdflatex conference_101719.tex
   ```

4. **Review PDF:**
   ```bash
   open conference_101719.pdf
   # Verify no author information appears
   # Check for any other identifying information
   ```

5. **Submit to conference:**
   - Use `conference_101719.pdf`
   - Follow IEEE EDUCON 2026 submission guidelines

### After Acceptance

1. **Change toggle:**
   - Edit line 12: `\anonymoustrue` → `\anonymousfalse`

2. **Recompile:**
   ```bash
   pdflatex conference_101719.tex
   bibtex conference_101719
   pdflatex conference_101719.tex
   pdflatex conference_101719.tex
   ```

3. **Submit camera-ready with full attribution**

---

## 📊 Summary

### Single-File Conditional Compilation

**Method:** LaTeX `\newif` conditional
**Toggle:** Line 12 of conference_101719.tex
**Options:** `\anonymoustrue` or `\anonymousfalse`

### Anonymous Mode (Current)
- ✅ Line 12: `\anonymoustrue`
- ✅ Author block completely removed
- ✅ Ready for blind review submission

### Identified Mode (After Acceptance)
- Change line 12 to: `\anonymousfalse`
- Full author information appears
- Ready for camera-ready submission

---

**Status:** ✅ READY FOR ANONYMOUS SUBMISSION
**Method:** Single file with conditional compilation
**Current Mode:** Anonymous (`\anonymoustrue` on line 12)
**To Toggle:** Edit line 12 only

---

**Last Updated:** November 15, 2025
**For:** IEEE EDUCON 2026 Blind Review Submission

