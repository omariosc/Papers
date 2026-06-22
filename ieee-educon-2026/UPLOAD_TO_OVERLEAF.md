# Upload Updated Files to Overleaf - Type 3 Font Fix

**Date:** November 17, 2025
**Issue:** Type 3 fonts in PDF
**Status:** ✅ Fixed locally - ready to upload to Overleaf

---

## Files Updated

### 1. Main LaTeX File
**File:** `conference_101719.tex`

**Changes made:**
- Added `\usepackage[T1]{fontenc}` for Type 1 font encoding
- Added `\usepackage{mathptmx}` for Times Roman Type 1 fonts
- Added `\pdfminorversion=7` for modern PDF support
- Font packages loaded BEFORE other packages (critical order)

### 2. Regenerated Figures (CRITICAL)
**Files:**
- `figures/figure2_disciplines.pdf` ✅ Regenerated
- `figures/figure3_satisfaction.pdf` ✅ Regenerated
- `figures/figure4_interests.pdf` ✅ Regenerated

**Changes in `scripts/generate_figures.py`:**
```python
# CRITICAL font settings added:
matplotlib.rcParams['pdf.fonttype'] = 42  # TrueType (not Type 3)
matplotlib.rcParams['ps.fonttype'] = 42
matplotlib.rcParams['pdf.use14corefonts'] = True
```

---

## Upload Instructions for Overleaf

### Step 1: Upload Main LaTeX File

1. Go to your Overleaf project
2. Click on `conference_101719.tex`
3. **Replace entire contents** with the updated file
4. Save (Ctrl+S / Cmd+S)

### Step 2: Upload Regenerated Figures ⚠️ CRITICAL

**You MUST upload the new figure files to Overleaf:**

1. In Overleaf, navigate to the `figures/` folder
2. Delete the old figure files:
   - `figure2_disciplines.pdf`
   - `figure3_satisfaction.pdf`
   - `figure4_interests.pdf`

3. Upload the NEW versions from your local `figures/` directory
   - Drag and drop OR use "Upload" button
   - Make sure to upload to the `figures/` folder

**Why this is critical:**
The old figures may have Type 3 fonts embedded. The new figures were generated with:
- `pdf.fonttype = 42` (TrueType, not Type 3)
- Proper font embedding settings

### Step 3: Verify Overleaf Settings

1. Click **Menu** (top left in Overleaf)
2. Under **Settings**:
   - **Compiler:** pdfLaTeX ✅
   - **TeX Live version:** 2023 or newer (select latest available) ✅
3. Click **Recompile**

### Step 4: Verify in Compiled PDF

After recompiling:

1. Download the compiled PDF from Overleaf
2. On your computer, check fonts:
   ```bash
   pdffonts conference_101719.pdf
   ```
3. **All fonts should be Type 1 or TrueType, NOT Type 3**

**Example good output:**
```
name                         type              emb
---------------------------- ----------------- ---
ABCDEF+NimbusRomNo9L-Regu    Type 1            yes
GHIJKL+DejaVuSerif           TrueType          yes
```

**Example bad output (should NOT see this):**
```
ABCDEF+TimesNewRomanPSMT     Type 3            yes  ❌
```

---

## Checklist

Before uploading to EDAS:

- [ ] Uploaded updated `conference_101719.tex` to Overleaf
- [ ] **Deleted old figure PDFs from Overleaf**
- [ ] **Uploaded NEW figure PDFs to Overleaf**
- [ ] Set Overleaf compiler to pdfLaTeX
- [ ] Set Overleaf to latest TeX Live version
- [ ] Recompiled successfully
- [ ] Downloaded PDF and verified fonts with `pdffonts`
- [ ] No Type 3 fonts in output
- [ ] Uploaded to EDAS
- [ ] EDAS validation passed (no fonttype error)

---

## What Was Changed

### In LaTeX Document

```latex
% OLD (had Type 3 fonts):
\usepackage{graphicx}
\usepackage{url}

% NEW (forces Type 1 fonts):
\pdfminorversion=7

\usepackage[T1]{fontenc}
\usepackage{mathptmx}  % Times Type 1 fonts

\usepackage{graphicx}
\usepackage{url}
```

### In Python Figure Generation

```python
# OLD (could create Type 3 fonts):
import matplotlib.pyplot as plt
matplotlib.rcParams['font.family'] = 'serif'

# NEW (forces TrueType):
import matplotlib.pyplot as plt
matplotlib.rcParams['pdf.fonttype'] = 42  # TrueType
matplotlib.rcParams['ps.fonttype'] = 42
matplotlib.rcParams['pdf.use14corefonts'] = True
matplotlib.rcParams['font.family'] = 'serif'
```

---

## If Still Getting Type 3 Error

### 1. Verify Figure Upload

Most common issue: **Old figures still in Overleaf**

- Make absolutely sure you DELETED the old PDFs
- Then uploaded the NEW PDFs
- Old and new have same filename, so you must delete first

### 2. Check Compilation Log in Overleaf

1. Click "Logs and output files"
2. Search for "Font"
3. Look for any Type 3 font loading
4. Check which file is loading Type 3 fonts

### 3. Try Alternative Font Package

If mathptmx doesn't work, try:

```latex
% Replace mathptmx with:
\usepackage{newtxtext}
\usepackage{newtxmath}
```

### 4. Nuclear Option: Remove All Figures Temporarily

```latex
% Comment out all figures:
% \begin{figure}
% ...
% \end{figure}
```

Recompile. If Type 3 error disappears, problem is definitely in figures.

---

## Expected Result

After uploading everything:

1. **Overleaf compilation:** ✅ Success, no font warnings
2. **Downloaded PDF fonts:** ✅ All Type 1 or TrueType
3. **EDAS upload:** ✅ Validation passes
4. **EDAS errors:** ❌ No "fonttype" error

---

## Files to Upload to Overleaf

1. `conference_101719.tex` (updated)
2. `figures/figure2_disciplines.pdf` (regenerated)
3. `figures/figure3_satisfaction.pdf` (regenerated)
4. `figures/figure4_interests.pdf` (regenerated)

**Total:** 1 .tex file + 3 .pdf figures = 4 files

---

## Alternative: Completely New Overleaf Project

If problems persist, you can:

1. Create a NEW Overleaf project
2. Upload ALL files fresh
3. This ensures no cached old figures or settings

---

**Need help?** See `OVERLEAF_TYPE3_FIX.md` for detailed troubleshooting

---

**Summary:** The Type 3 font issue was in BOTH the LaTeX file (fonts) and the figures (matplotlib fonts). Both have been fixed. Upload the updated files to Overleaf and recompile.
