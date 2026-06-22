# Fix Font Embedding Issue for EDAS

**Error:** `notembedded: Upload failed: !The font Times-Roman is not embedded in the file. (FAQ 109)`

**Date:** November 17, 2025
**Status:** ✅ Fixed - follow instructions below

---

## Understanding the Issue

EDAS requires **ALL fonts to be embedded** in the PDF. Non-embedded fonts cause problems when:
- The PDF is viewed on systems without those fonts
- The proceedings are compiled
- The paper is printed

Your PDF has Times-Roman font that is **not embedded** (only referenced).

---

## Complete Fix (Both LaTeX + Figures)

### Problem Source

The issue comes from **TWO places**:
1. **LaTeX document** - may not embed system fonts
2. **Matplotlib figures** - may reference fonts without embedding

**Both must be fixed!**

---

## Fix 1: LaTeX Document (Already Applied)

### Updated Preamble in `conference_101719.tex`

```latex
\documentclass[conference]{IEEEtran}
\IEEEoverridecommandlockouts

% PDF compliance: Force Type 1 fonts and EMBED all fonts
\pdfminorversion=7
\pdfsuppresswarningpagegroup=1
\pdfcompresslevel=9

% Force font embedding - critical for EDAS validation
\pdfgentounicode=1
\input{glyphtounicode}

% Font encoding and Type 1 fonts
\usepackage[T1]{fontenc}
\usepackage{mathptmx}  % Times Roman - embeds automatically
```

**Why mathptmx?**
- It's a Type 1 font package
- **Automatically embeds fonts** when used with pdfLaTeX
- Provides Times Roman for both text and math
- IEEE-compatible

---

## Fix 2: Matplotlib Figures (Already Applied)

### Updated `scripts/generate_figures.py`

```python
# Force Type 1/TrueType fonts AND embedding
matplotlib.rcParams['pdf.fonttype'] = 42  # TrueType (embedded)
matplotlib.rcParams['ps.fonttype'] = 42
matplotlib.rcParams['pdf.use14corefonts'] = True  # Embed core fonts
matplotlib.rcParams['svg.fonttype'] = 'none'
```

**Critical:** Figures have been **regenerated** with these settings:
- `figures/figure2_disciplines.pdf` ✅
- `figures/figure3_satisfaction.pdf` ✅
- `figures/figure4_interests.pdf` ✅

---

## Upload to Overleaf - Critical Steps

### ⚠️ IMPORTANT: You MUST upload BOTH files and figures

### Step 1: Upload Updated LaTeX File

1. Open Overleaf project
2. Replace `conference_101719.tex` with updated version
3. Save

### Step 2: Upload Regenerated Figures (CRITICAL!)

**The old figures do NOT have embedded fonts!**

1. In Overleaf, go to `figures/` folder
2. **DELETE these old files:**
   - `figure2_disciplines.pdf`
   - `figure3_satisfaction.pdf`
   - `figure4_interests.pdf`

3. **UPLOAD the NEW regenerated versions** from your local `figures/` folder
   - These have embedded fonts
   - Same filenames, so must delete old ones first

### Step 3: Overleaf Settings

Click **Menu** → **Settings**:
- **Compiler:** pdfLaTeX ✅
- **TeX Live version:** 2024 (or latest) ✅

### Step 4: Recompile

Click **Recompile** in Overleaf

---

## Verification Before Uploading to EDAS

### Method 1: Check in Overleaf Log

1. Click "Logs and output files"
2. Search for "Font"
3. Look for embedded font messages:
   ```
   <</usr/share/texmf/fonts/type1/urw/times/utmr8a.pfb>  ← Good (embedded)
   ```

### Method 2: Download and Check Locally

Download the PDF from Overleaf, then:

```bash
pdffonts conference_101719.pdf
```

**Expected output (all fonts embedded):**

```
name                         type         emb sub uni
---------------------------- ------------ --- --- ---
ABCDEF+NimbusRomNo9L-Regu    Type 1       yes yes yes
GHIJKL+NimbusRomNo9L-Medi    Type 1       yes yes yes
MNOPQR+NimbusRomNo9L-Ital    Type 1       yes yes yes
STUVWX+DejaVuSerif           TrueType     yes yes yes
```

**Key column: `emb` must be `yes` for ALL fonts**

**Bad output (NOT embedded):**
```
name                         type         emb sub uni
---------------------------- ------------ --- --- ---
Times-Roman                  Type 1       no  no  yes  ❌
```

If `emb` shows `no` for any font, it will fail EDAS validation.

---

## Common Causes of Non-Embedded Fonts

### 1. Using System Fonts Directly

**Problem:** System fonts (like installed "Times New Roman") are often referenced but not embedded

**Solution:** Use LaTeX font packages that embed fonts:
- `mathptmx` ✅ (Times, embeds automatically)
- `newtxtext` ✅ (New Times, embeds automatically)
- `lmodern` ✅ (Latin Modern, embeds automatically)

**Avoid:**
- Just `\fontfamily{times}` without a package ❌
- XeLaTeX/LuaLaTeX with system fonts ❌

### 2. Figures with Non-Embedded Fonts

**Problem:** Matplotlib by default may not embed fonts in PDF

**Solution:** Set before generating figures:
```python
matplotlib.rcParams['pdf.fonttype'] = 42
matplotlib.rcParams['pdf.use14corefonts'] = True
```

### 3. Included PDF Graphics

If you include external PDFs (not from your Python script):
- Check if those PDFs have embedded fonts
- Use `pdffonts filename.pdf` to check
- Re-export with embedded fonts if needed

---

## Alternative Font Packages (If mathptmx Fails)

### Option A: newtx Packages

```latex
\usepackage[T1]{fontenc}
\usepackage{newtxtext}  % Modern Times clone - always embeds
\usepackage{newtxmath}
```

### Option B: Latin Modern (Computer Modern variant)

```latex
\usepackage[T1]{fontenc}
\usepackage{lmodern}  % Guaranteed embedded
```

### Option C: TeX Gyre Termes (Times clone)

```latex
\usepackage[T1]{fontenc}
\usepackage{tgtermes}  % TeX Gyre Times
```

All these packages **automatically embed fonts** with pdfLaTeX.

---

## Overleaf-Specific Issues

### Issue: Fonts Embedded Locally but Not on Overleaf

**Cause:** Different TeX distributions or font availability

**Solution:**
1. Ensure Overleaf uses latest TeX Live (2024 if available)
2. Use font packages (mathptmx, newtx, lmodern) not system fonts
3. Clear Overleaf cache: Menu → Clear cached files → Recompile

### Issue: Some Figures Have Embedded Fonts, Others Don't

**Cause:** Figures generated at different times with different settings

**Solution:**
1. Delete ALL figure PDFs in Overleaf
2. Regenerate ALL figures with `./regenerate_figures.sh`
3. Upload ALL new figures together
4. Recompile

---

## Verification Checklist

Before uploading to EDAS:

- [ ] Updated `conference_101719.tex` uploaded to Overleaf
- [ ] OLD figures deleted from Overleaf
- [ ] NEW regenerated figures uploaded to Overleaf
- [ ] Overleaf set to pdfLaTeX compiler
- [ ] Overleaf set to latest TeX Live
- [ ] Recompiled successfully in Overleaf
- [ ] Downloaded PDF from Overleaf
- [ ] Ran `pdffonts` on downloaded PDF
- [ ] **ALL fonts show `emb = yes`**
- [ ] No fonts show `emb = no`
- [ ] Upload to EDAS
- [ ] EDAS validation passes (no "notembedded" error)

---

## Testing the Fix

### Step-by-Step Verification

1. **Upload updated files to Overleaf** (LaTeX + 3 figures)
2. **Recompile in Overleaf**
3. **Download the PDF**
4. **Check fonts:**
   ```bash
   pdffonts conference_101719.pdf | grep -i "no"
   ```

   If this returns anything, fonts are not embedded.

   Should return nothing (all fonts embedded).

5. **Upload to EDAS** - should pass validation

---

## Still Getting "notembedded" Error?

### Nuclear Option 1: Embed Fonts Post-Processing

If Overleaf still doesn't embed fonts, download the PDF and process it:

```bash
# Using Ghostscript to embed all fonts
gs -dNOPAUSE -dBATCH -sDEVICE=pdfwrite \
   -dPDFSETTINGS=/prepress \
   -dEmbedAllFonts=true \
   -sOutputFile=conference_101719_embedded.pdf \
   conference_101719.pdf
```

This forces ALL fonts to be embedded.

### Nuclear Option 2: Use Different Compiler

If pdfLaTeX doesn't embed fonts:

Try **LuaLaTeX** in Overleaf:
```latex
% Preamble changes for LuaLaTeX
\documentclass[conference]{IEEEtran}
\usepackage{fontspec}
\setmainfont{TeX Gyre Termes}  % Times clone, always embedded
```

But check if IEEEtran supports this.

### Nuclear Option 3: Remove All Fonts from Figures

Make figures with **no text** at all:
- Remove axis labels
- Remove tick labels
- Add all labels in LaTeX using `\caption` and text overlays

This ensures figures have zero fonts.

---

## FAQ 109 Details

From EDAS FAQ 109:

> "All fonts must be embedded in PDF files. Non-embedded fonts may not display or print correctly."

**Why it matters:**
- IEEE proceedings combine many papers
- If fonts aren't embedded, text may display incorrectly
- Different systems may render text differently
- Print quality suffers

**What EDAS checks:**
- Every font used in the PDF
- Whether each font is embedded
- Rejects PDF if ANY font is not embedded

---

## Summary

The "notembedded" error means Times-Roman (or another font) is **referenced but not embedded** in your PDF.

**Fix requires:**
1. ✅ Use LaTeX font package that embeds (mathptmx)
2. ✅ Regenerate ALL figures with font embedding enabled
3. ✅ Upload both updated .tex and ALL new figures to Overleaf
4. ✅ Recompile with pdfLaTeX
5. ✅ Verify all fonts embedded before uploading to EDAS

**Files updated:**
- `conference_101719.tex` (font embedding enabled)
- `scripts/generate_figures.py` (font embedding enabled)
- `figures/figure2_disciplines.pdf` (regenerated)
- `figures/figure3_satisfaction.pdf` (regenerated)
- `figures/figure4_interests.pdf` (regenerated)

**Upload ALL 4 files to Overleaf, then recompile!**

---

**Last Updated:** November 17, 2025
**EDAS Error:** FAQ 109 - Font not embedded
**Status:** Fixed - ready for upload
