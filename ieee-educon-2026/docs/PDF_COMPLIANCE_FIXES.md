# PDF Compliance Fixes for IEEE EDUCON 2026

**Date:** November 17, 2025
**Status:** ✅ Fixed

---

## EDAS Validation Errors

The original PDF had three compliance issues reported by EDAS:

1. **Bookmarks not allowed** (FAQ 115)
2. **PDF links (URLs) not allowed** (FAQ 221)
3. **Font TimesNewRomanPSMT is Type 3** (Type 3 fonts not allowed)

---

## Fixes Applied

### 1. Disabled Bookmarks

**Changed in `conference_101719.tex` (line 41):**

```latex
% BEFORE:
bookmarks=true,
bookmarksnumbered=true,

% AFTER:
bookmarks=false,
```

**Verification:** Open compiled PDF → Check Bookmarks panel → Should be empty

---

### 2. Disabled PDF Links

**Changed in `conference_101719.tex` (lines 42-45):**

```latex
% ADDED:
hidelinks,                    % Removes link highlighting
pdfborder={0 0 0}            % No borders on links

% ADDED after hyperref:
\hypersetup{draft}            % Disables all hyperlink creation
```

**Effect:**
- `hidelinks` - Removes colored boxes around links
- `pdfborder={0 0 0}` - Ensures no borders
- `\hypersetup{draft}` - **Completely disables hyperlinks** while keeping PDF metadata

**Verification:**
- Click on citations in PDF → Should NOT jump to bibliography
- Click on URLs in bibliography → Should NOT be clickable
- All text should be plain, non-interactive

---

### 3. Fixed Type 3 Font Issue

**Changed in `conference_101719.tex` (lines 31-32):**

```latex
% ADDED before hyperref:
\usepackage[T1]{fontenc}      % T1 font encoding (Type 1 fonts)
\usepackage{times}            % Times font package (Type 1)
```

**Why this fixes it:**
- **Default LaTeX fonts** use Computer Modern which can embed as Type 3 (bitmap)
- **`times` package** uses PostScript Times fonts which are **Type 1** (vector)
- **`[T1]{fontenc}`** ensures proper font encoding and prevents Type 3 embedding
- IEEE prefers **Times, Helvetica, Courier** - all available as Type 1 fonts

**Verification:**
```bash
pdffonts conference_101719.pdf
```

**Expected output:**
```
name                         type              encoding
---------------------------- ----------------- ----------------
ABCDEF+Times-Roman           Type 1            Custom
GHIJKL+Times-Bold            Type 1            Custom
MNOPQR+Times-Italic          Type 1            Custom
```

**All fonts must show "Type 1" or "TrueType", NEVER "Type 3"**

---

## Complete LaTeX Changes

### Original Configuration
```latex
\usepackage{graphicx}
\usepackage{textcomp}
\usepackage{xcolor}
\usepackage{url}

\usepackage[pdftex,
            pdfauthor={...},
            pdftitle={...},
            bookmarks=true,
            bookmarksnumbered=true,
            colorlinks=true,
            linkcolor=black]{hyperref}
```

### Fixed Configuration
```latex
\usepackage{graphicx}
\usepackage{textcomp}
\usepackage{xcolor}
\usepackage{url}

% PDF compliance for IEEE submission (no bookmarks, no links)
% Font configuration for Type 1 fonts (not Type 3)
\usepackage[T1]{fontenc}
\usepackage{times}
\usepackage[pdftex,
            pdfauthor={IEEE EDUCON 2026 Submission},
            pdftitle={Reflections from a Free Workshop Series Teaching Artificial Intelligence to Non-Specialists},
            pdfsubject={Equity, Diversity, and Inclusion in Engineering Education},
            pdfkeywords={artificial intelligence education, interdisciplinary learning, non-specialist AI literacy, equity diversity and inclusion, engineering education},
            pdfproducer={LaTeX with IEEEtran},
            pdfcreator={pdfLaTeX},
            pdflang={en-US},
            bookmarks=false,
            hidelinks,
            unicode=true,
            pdfborder={0 0 0}]{hyperref}
\hypersetup{draft}
```

---

## Compilation Instructions

### Using the Script (Recommended)

```bash
./compile_for_submission.sh
```

This script:
1. Cleans previous build files
2. Runs complete LaTeX compilation (pdflatex → bibtex → pdflatex × 2)
3. Provides verification instructions

### Manual Compilation

```bash
pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

---

## Verification Checklist

Before submitting to EDAS, verify:

### ✅ 1. No Bookmarks
```
Adobe Acrobat → Bookmarks panel → Should be empty
```

### ✅ 2. No Links
```
Click on citations [1], [2], etc. → Should NOT jump
Click on URLs in references → Should NOT be clickable
```

### ✅ 3. Type 1 Fonts Only
```bash
pdffonts conference_101719.pdf
```

**All fonts MUST show:**
- `Type 1` ✅ (vector fonts)
- `TrueType` ✅ (acceptable)

**NOT:**
- `Type 3` ❌ (bitmap fonts - will fail EDAS validation)

### ✅ 4. File Size Check
With proper Type 1 fonts, PDF should be smaller and clearer than with Type 3 fonts.

---

## Understanding the Issues

### Why Bookmarks Are Not Allowed

IEEE conference proceedings are compiled into a single PDF. Bookmarks from individual papers would create navigation conflicts. EDAS automatically generates bookmarks for the full proceedings.

### Why Links Are Not Allowed

Similar to bookmarks - individual paper links could:
1. Break when papers are combined into proceedings
2. Create security/privacy issues
3. Point to incorrect locations in combined PDF

**Solution:** All links disabled via `\hypersetup{draft}` mode

### Why Type 3 Fonts Are Not Allowed

**Type 3 fonts** are bitmap fonts that:
- Don't scale well (look pixelated when zoomed)
- Have larger file sizes
- Don't print cleanly
- Can't be searched properly

**Type 1 fonts** are vector fonts that:
- Scale perfectly at any resolution
- Have smaller file sizes when embedded
- Print cleanly
- Support proper text extraction and search

IEEE requires **professional print quality**, which means Type 1 or TrueType only.

---

## Troubleshooting

### Issue: Font still shows Type 3

**Solution 1:** Ensure `times` package loads BEFORE any math packages
```latex
\usepackage[T1]{fontenc}
\usepackage{times}            % BEFORE amsmath, etc.
\usepackage{amsmath,amssymb,amsfonts}
```

**Solution 2:** Check for custom fonts in figures
```bash
# If figures have embedded fonts, regenerate with proper settings
```

**Solution 3:** Use `lmodern` package (Latin Modern fonts - Type 1)
```latex
\usepackage[T1]{fontenc}
\usepackage{lmodern}
```

### Issue: Links still appear clickable

**Verify `\hypersetup{draft}` is present** after `\usepackage{hyperref}`

**Alternative:** Remove hyperref entirely if not needed for metadata
```latex
% Comment out hyperref if metadata not required
% \usepackage{hyperref}
```

### Issue: Bibliography URLs create links

**In `.bib` file entries:**
- URLs in `note` field are plain text (not clickable with `\hypersetup{draft}`)
- URLs in `url` field would normally be clickable, but draft mode disables this

**Verification:** Test clicking bibliography URLs in PDF - should be plain text

---

## EDAS Re-Validation

After fixing and recompiling:

1. **Upload new PDF** to EDAS
2. **Wait for automatic validation** (usually < 1 minute)
3. **Check validation report**

**Expected result:**
```
✓ Bookmarks: None found (compliant)
✓ Links: None found (compliant)
✓ Fonts: All Type 1 or TrueType (compliant)
```

If any issues persist, check `conference_101719.log` for warnings.

---

## Additional Notes

### Keeping Metadata

Even with `\hypersetup{draft}`, PDF metadata is preserved:
- Title
- Author
- Subject
- Keywords
- Language

This is useful for:
- Search indexing
- Digital libraries
- Citation management tools

### Accessibility Impact

Disabling hyperlinks reduces accessibility for screen readers. However:
- IEEE proceedings will add proper navigation
- Digital library versions may re-enable links
- Print versions don't need links

For camera-ready submission after acceptance, check if IEEE allows links in final version.

---

## Summary of Changes

| Issue | Fix | File Modified |
|-------|-----|---------------|
| Bookmarks enabled | `bookmarks=false` | conference_101719.tex |
| Links active | `hidelinks`, `\hypersetup{draft}` | conference_101719.tex |
| Type 3 fonts | `\usepackage[T1]{fontenc}`, `\usepackage{times}` | conference_101719.tex |

**Result:** IEEE EDUCON 2026 compliant PDF ready for submission

---

**Last Updated:** November 17, 2025
**Conference:** IEEE EDUCON 2026
**Submission System:** EDAS

