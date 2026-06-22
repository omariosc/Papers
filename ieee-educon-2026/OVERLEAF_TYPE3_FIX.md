# Fixing Type 3 Font Issues on Overleaf

**Problem:** `fonttype: Font TimesNewRomanPSMT is of type Type 3.`

---

## Quick Fix Steps

### Step 1: Update Main Document (Already Done)

The following changes have been applied to `conference_101719.tex`:

```latex
% At the very top, right after \documentclass
\pdfminorversion=7
\pdfsuppresswarningpagegroup=1

% Font packages BEFORE any other packages
\usepackage[T1]{fontenc}
\usepackage{mathptmx}  % Times Roman Type 1 fonts
```

### Step 2: Check Overleaf Compiler Settings

1. In Overleaf, click **Menu** (top left)
2. Under **Settings**, ensure:
   - **Compiler:** pdfLaTeX (NOT XeLaTeX or LuaLaTeX)
   - **TeX Live version:** 2023 or newer (latest available)
3. Click **Recompile**

### Step 3: Check PDF Figures

Type 3 fonts can come from **embedded figures**. Check if your figures contain fonts:

**Figure files in this project:**
- `figures/figure2_disciplines.pdf`
- `figures/figure3_satisfaction.pdf`
- `figures/figure4_interests.pdf`
- `figures/working_photo.pdf` (or `.jpg`)

**If using PDF figures generated from Python/matplotlib:**

The figures were generated with `scripts/generate_figures.py`. These should already be font-free (pure vector graphics), but verify:

```bash
# On your local machine, check:
pdffonts figures/figure2_disciplines.pdf
pdffonts figures/figure3_satisfaction.pdf
pdffonts figures/figure4_interests.pdf
```

**Expected output:** "No fonts" or only Type 1 fonts

**If fonts appear in figures:**
Regenerate figures ensuring no text uses fonts, or embed text as paths/curves.

---

## Alternative Solutions (If Above Doesn't Work)

### Solution A: Use Computer Modern (Latin Modern) Fonts

```latex
% Replace mathptmx with:
\usepackage[T1]{fontenc}
\usepackage{lmodern}  % Latin Modern - guaranteed Type 1
```

### Solution B: Use newtx Package (Modern Times Alternative)

```latex
% Replace mathptmx with:
\usepackage[T1]{fontenc}
\usepackage{newtxtext}  % Times-like text fonts
\usepackage{newtxmath}  % Times-like math fonts
```

### Solution C: Embed All Fonts Explicitly

Add this right before `\begin{document}`:

```latex
\pdfmapfile{+pdftex.map}
```

### Solution D: Download PDF and Check Fonts Locally

1. Download the compiled PDF from Overleaf
2. On your computer, run:
   ```bash
   pdffonts conference_101719.pdf
   ```
3. Look for any "Type 3" fonts in the output
4. This tells you exactly which font is causing the issue

---

## Common Causes of Type 3 Fonts

### 1. Figures with Embedded Fonts

**Check:** Do your PDF figures contain text?
**Fix:** Regenerate figures with text converted to paths

**In Python matplotlib:**
```python
import matplotlib
matplotlib.rcParams['pdf.fonttype'] = 42  # TrueType
# OR
matplotlib.rcParams['pdf.fonttype'] = 3   # Type 3 (AVOID THIS)

# For Type 1 fonts:
matplotlib.rcParams['ps.fonttype'] = 42
```

**In your `generate_figures.py`, add at the top:**
```python
import matplotlib
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['ps.fonttype'] = 42
```

Then regenerate all figures.

### 2. Math Fonts Not Properly Loaded

If math symbols use Type 3 fonts:

```latex
% Ensure math fonts are Type 1
\usepackage{mathptmx}  % Already added
\usepackage{amsmath}    % Load after mathptmx
```

### 3. Special Symbols or Characters

Check for:
- `\texttt{}` (typewriter text)
- `\textsc{}` (small caps)
- Special math symbols

These might load additional fonts. Replace with standard equivalents if possible.

---

## Debugging in Overleaf

### View Compilation Log

1. Click **Logs and output files** (next to Recompile)
2. Search for:
   - "Font" warnings
   - "Type 3" mentions
   - Font loading messages
3. Look for lines like:
   ```
   {/usr/share/texmf/fonts/type1/...}
   {/usr/share/texmf/fonts/type3/...}  <- THIS IS THE PROBLEM
   ```

### Check Which Fonts Are Used

Add this temporarily before `\begin{document}`:

```latex
\listfiles  % Lists all files loaded, including fonts
```

After compiling, check the log for font file paths.

---

## Verification After Fix

### In Overleaf

After recompiling, download the PDF and verify:

```bash
pdffonts conference_101719.pdf
```

**Good output:**
```
name                         type              emb sub uni
---------------------------- ----------------- --- --- ---
ABCDEF+NimbusRomNo9L-Regu    Type 1            yes yes yes
GHIJKL+NimbusRomNo9L-Medi    Type 1            yes yes yes
```

**Bad output:**
```
ABCDEF+TimesNewRomanPSMT     Type 3            yes yes yes  <- PROBLEM
```

### In EDAS

After fixing and uploading:
- EDAS validation should pass
- No "fonttype" error

---

## Nuclear Option: Force PDF/A Compliance

If nothing else works, force PDF/A-1b compliance (which only allows Type 1/TrueType):

```latex
\usepackage[a-1b]{pdfx}  % PDF/A-1b compliance
```

**Note:** This might conflict with IEEEtran. Use only as last resort.

---

## Recommended Complete Preamble for Overleaf

```latex
\documentclass[conference]{IEEEtran}
\IEEEoverridecommandlockouts

% PDF settings
\pdfminorversion=7
\pdfsuppresswarningpagegroup=1

% Fonts - CRITICAL ORDER
\usepackage[T1]{fontenc}
\usepackage{mathptmx}        % Type 1 Times fonts

% Standard packages
\usepackage{cite}
\usepackage{amsmath,amssymb,amsfonts}
\usepackage{graphicx}
\usepackage{textcomp}
\usepackage{url}

% Hyperref with draft mode (no links)
\usepackage[bookmarks=false,hidelinks,pdfborder={0 0 0}]{hyperref}
\hypersetup{draft}

\begin{document}
...
```

---

## Still Not Working?

### Check Figure Files

The most common remaining cause is **figures with embedded Type 3 fonts**.

**Quick test:** Temporarily remove all figures:

```latex
% Comment out all \includegraphics lines
% \includegraphics[width=0.48\textwidth]{figures/figure2_disciplines}
```

Recompile. If Type 3 error disappears, the problem is in your figures.

**Fix for Python-generated figures:**

```python
# At the top of generate_figures.py
import matplotlib
matplotlib.use('pdf')
matplotlib.rcParams['pdf.fonttype'] = 42  # TrueType (acceptable)
matplotlib.rcParams['ps.fonttype'] = 42
matplotlib.rcParams['pdf.use14corefonts'] = True
matplotlib.rcParams['axes.unicode_minus'] = False

# Rest of your code...
plt.savefig('figure.pdf', bbox_inches='tight', dpi=600)
```

Then regenerate ALL figures and reupload to Overleaf.

---

## Contact Overleaf Support

If the issue persists after all these steps:

1. The problem might be Overleaf-specific
2. Contact: support@overleaf.com
3. Mention: "Type 3 fonts with mathptmx and IEEEtran"
4. Share: Minimal example showing the issue

---

## Summary Checklist

- [ ] Updated preamble with `\usepackage{mathptmx}`
- [ ] Set Overleaf compiler to **pdfLaTeX**
- [ ] Set Overleaf to latest **TeX Live** version
- [ ] Recompiled in Overleaf
- [ ] Downloaded PDF and ran `pdffonts` locally
- [ ] Checked if figures contain fonts
- [ ] Regenerated figures with proper settings (if needed)
- [ ] Verified no Type 3 fonts remain
- [ ] Uploaded to EDAS and passed validation

---

**Last Updated:** November 17, 2025
**For:** Overleaf + IEEE EDUCON 2026 Submission
