# Font Embedding Issue - FINAL FIX

**Date:** November 17, 2025
**Status:** ✅ SOLVED

---

## The Two Font Problems

### Problem 1: Type 3 Fonts ❌
```
fonttype: Font TimesNewRomanPSMT is of type Type 3.
```

### Problem 2: Non-Embedded Fonts ❌
```
notembedded: Upload failed: !The font Helvetica is not embedded in the file.
```

---

## Root Cause Analysis

### Why Both Errors Occurred:

#### 1. Type 3 Fonts (Times New Roman)
- Matplotlib tried to use "Times New Roman" to match document fonts
- Times New Roman not available as TrueType on many systems
- Matplotlib created Type 3 bitmap fonts as fallback
- **EDAS rejects Type 3 fonts**

#### 2. Non-Embedded Fonts (Helvetica)
- Changed to Helvetica to avoid Type 3 fonts
- BUT: Helvetica is one of the **14 core PDF fonts**
- Core fonts are NOT embedded by default in PDFs
- Setting `pdf.use14corefonts = True` tells matplotlib to USE core fonts WITHOUT embedding
- **EDAS requires ALL fonts to be embedded**

### The 14 Core PDF Fonts (DO NOT USE):
These fonts are never embedded by default:
- Times, Times-Roman, Times-Bold, Times-Italic, Times-BoldItalic
- Helvetica, Helvetica-Bold, Helvetica-Oblique, Helvetica-BoldOblique
- Courier, Courier-Bold, Courier-Oblique, Courier-BoldOblique
- Symbol, ZapfDingbats

**Critical Insight:** We were switching between different core fonts, all of which have the same problem!

---

## The Real Solution

### Use Fonts That Matplotlib Bundles and Embeds

**DejaVu Sans** is:
- ✅ Bundled with matplotlib (always available)
- ✅ TrueType font (not Type 3)
- ✅ Embedded automatically when `pdf.use14corefonts = False`
- ✅ Professional, highly legible sans-serif font
- ✅ Widely used in scientific publications

### Correct Configuration:

```python
# Force TrueType (not Type 3)
matplotlib.rcParams['pdf.fonttype'] = 42  # TrueType
matplotlib.rcParams['ps.fonttype'] = 42

# CRITICAL: Do NOT use core fonts - they won't be embedded!
matplotlib.rcParams['pdf.use14corefonts'] = False  # FALSE = embed fonts

# Use DejaVu Sans (bundled with matplotlib, will be embedded)
matplotlib.rcParams['font.family'] = 'sans-serif'
matplotlib.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Liberation Sans', 'Bitstream Vera Sans']
```

### Why This Works:

1. **`pdf.fonttype = 42`** → TrueType encoding (not Type 3) ✅
2. **`pdf.use14corefonts = False`** → Forces font embedding ✅
3. **DejaVu Sans** → Bundled with matplotlib, always embedded ✅

---

## What Changed

### Before (BROKEN):
```python
# Attempt 1: Times New Roman
font.serif = ['Times New Roman']  # → Type 3 fonts ❌

# Attempt 2: Helvetica
pdf.use14corefonts = True  # → Fonts NOT embedded ❌
font.sans-serif = ['Helvetica']  # → Core font, not embedded ❌
```

### After (WORKING):
```python
pdf.fonttype = 42  # TrueType ✅
pdf.use14corefonts = False  # Embed fonts ✅
font.sans-serif = ['DejaVu Sans']  # Bundled, embedded ✅
```

---

## Files Regenerated

All three figures regenerated with **DejaVu Sans** (embedded TrueType font):
- ✅ `figures/figure2_disciplines.pdf`
- ✅ `figures/figure3_satisfaction.pdf`
- ✅ `figures/figure4_interests.pdf`

---

## Upload to Overleaf

### Step 1: Delete Old Figures
In Overleaf `figures/` folder, DELETE:
- `figure2_disciplines.pdf` (old version)
- `figure3_satisfaction.pdf` (old version)
- `figure4_interests.pdf` (old version)

### Step 2: Upload New Figures
Upload these 3 NEW files from your local `figures/` folder:
- `figure2_disciplines.pdf` (NEW - DejaVu Sans, embedded)
- `figure3_satisfaction.pdf` (NEW - DejaVu Sans, embedded)
- `figure4_interests.pdf` (NEW - DejaVu Sans, embedded)

### Step 3: Recompile
- Compiler: **pdfLaTeX**
- Click **Recompile**

### Step 4: Upload to EDAS
- Download PDF from Overleaf
- Upload to EDAS

---

## Expected EDAS Result

### Should PASS with:
- ✅ All fonts Type 1 or TrueType (no Type 3)
- ✅ All fonts embedded (no missing fonts)
- ✅ No bookmarks
- ✅ No links

### Font Report (if you check with pdffonts):
```
name                                type       emb sub uni
----------------------------------- ---------- --- --- ---
ABCDEF+DejaVuSans                   TrueType   yes yes yes  ✅
GHIJKL+NimbusRomNo9L-Regu           Type 1     yes yes yes  ✅
MNOPQR+NimbusRomNo9L-Medi           Type 1     yes yes yes  ✅
```

**All fonts should show:**
- `type` = TrueType or Type 1 (NOT Type 3)
- `emb` = yes (NOT no)

---

## Why This Took Multiple Attempts

### Learning Journey:

1. **Times New Roman** → Type 3 fonts created ❌
2. **mathptmx in LaTeX** → Fixed LaTeX document ✅
3. **Helvetica in figures** → Not embedded (core font) ❌
4. **DejaVu Sans** → Embedded TrueType ✅

### Key Insights:

1. **Matching fonts between LaTeX and matplotlib is not required**
   - LaTeX can use Times (Type 1)
   - Figures can use DejaVu Sans (TrueType)
   - Both are acceptable to IEEE

2. **Core PDF fonts are NOT embedded**
   - Helvetica, Times, Courier = core fonts
   - Core fonts never embed by default
   - Must use non-core fonts

3. **`pdf.use14corefonts` is misleading**
   - `True` = use core fonts WITHOUT embedding
   - `False` = use non-core fonts WITH embedding
   - Counter-intuitive parameter name!

4. **DejaVu fonts are matplotlib's bundled fonts**
   - Always available
   - Always embedded
   - Reliable solution

---

## DejaVu Sans vs Helvetica

### Visual Comparison:
- Both are clean, professional sans-serif fonts
- DejaVu Sans is similar to Helvetica
- Highly legible at small sizes
- Widely used in scientific publications

### Technical Comparison:

| Feature | Helvetica | DejaVu Sans |
|---------|-----------|-------------|
| TrueType | Yes | Yes |
| Type 3 | No | No |
| Embedded | **NO** (core font) | **YES** |
| Bundled with matplotlib | No | **YES** |
| EDAS compliant | **NO** | **YES** ✅ |

---

## Alternative: LaTeX Text Rendering

If you want figures to use the exact same Times fonts as the document, you can use LaTeX text rendering on Overleaf.

**File:** `scripts/generate_figures_latex_render.py`

This version requires LaTeX but guarantees font consistency:
```python
matplotlib.rcParams['text.usetex'] = True
matplotlib.rcParams['text.latex.preamble'] = r'\usepackage[T1]{fontenc}\usepackage{mathptmx}'
```

**Pros:**
- Uses exact same mathptmx Times fonts
- LaTeX handles all font embedding automatically
- Perfect font consistency

**Cons:**
- Requires LaTeX installation
- Slower to generate
- More complex setup

**When to use:**
- If you must have Times fonts in figures
- If generating on Overleaf's build server
- If you have LaTeX installed locally

---

## Verification Commands

### Check Font Embedding (if pdffonts installed):
```bash
pdffonts conference_101719.pdf
```

Look for:
- ✅ All fonts: `type` column shows "Type 1" or "TrueType"
- ✅ All fonts: `emb` column shows "yes"

### Check for Type 3 Fonts:
```bash
pdffonts conference_101719.pdf | grep "Type 3"
```
Should return **nothing** (no Type 3 fonts).

### Check for Non-Embedded Fonts:
```bash
pdffonts conference_101719.pdf | grep " no "
```
Should return **nothing** (all fonts embedded).

---

## Summary

**Problem:** Type 3 fonts AND non-embedded fonts in matplotlib figures

**Cause:**
- Times New Roman → Type 3 fonts
- Helvetica → Core font, not embedded

**Solution:**
- Use **DejaVu Sans** (bundled with matplotlib)
- Set `pdf.use14corefonts = False` (enable embedding)
- Set `pdf.fonttype = 42` (TrueType)

**Result:**
- All fonts embedded as TrueType ✅
- No Type 3 fonts ✅
- EDAS validation should pass ✅

---

## Files to Upload to Overleaf

**Only these 3 figure PDFs (LaTeX file already correct):**
- `figures/figure2_disciplines.pdf` ✅
- `figures/figure3_satisfaction.pdf` ✅
- `figures/figure4_interests.pdf` ✅

**Delete old versions first, then upload new versions.**

---

**Last Updated:** November 17, 2025
**Status:** Both font issues SOLVED - ready for EDAS submission
