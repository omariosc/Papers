# Paper Status and Version Control

**Last Updated:** November 15, 2025

---

## ✅ CURRENT STATUS: SINGLE FILE WITH CONDITIONAL COMPILATION

The paper now uses a **SINGLE LaTeX file** with a simple toggle for anonymous/identified modes.

---

## File Structure

### Main File (ONLY file needed)
**`conference_101719.tex`** - **SINGLE FILE WITH TOGGLE**
- Line 12 controls anonymous vs identified mode
- `\anonymoustrue` - Anonymous for blind review (CURRENT)
- `\anonymousfalse` - Identified for camera-ready
- **This is the ONLY file you need to compile**

### Backup Files (for reference only)
- `conference_101719_identified.tex` - Backup copy
- `conference_101719_anonymous.tex` - Backup copy
- `conference_101719_backup.tex` - Previous version backup

---

## How It Works

### Anonymous Mode (Current - Blind Review)
**Line 12:** `\anonymoustrue`

**Effect:**
- Author block is completely removed
- Paper shows title only, no author/affiliation information
- Ready for blind review submission

### Identified Mode (Camera-Ready After Acceptance)
**Line 12:** `\anonymousfalse`

**Effect:**
- Full author information appears:
  - Author: Omar Choudhry
  - Email: O.Choudhry@leeds.ac.uk
  - Institution: University of Leeds
  - Location: Leeds, United Kingdom
  - ORCID: 0000-0003-4434-3550

---

## Quick Actions

### To Compile Anonymous Paper (Current Mode)
```bash
# Verify line 12 shows: \anonymoustrue
pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

### To Switch to Identified Version (After Acceptance)
```bash
# 1. Edit conference_101719.tex line 12:
#    Change: \anonymoustrue
#    To:     \anonymousfalse

# 2. Recompile
pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

---

## Technical Details

### LaTeX Conditional Compilation

The file uses standard LaTeX conditionals:

```latex
% Lines 11-12: Declaration and toggle
\newif\ifanonymous
\anonymoustrue     % CHANGE THIS LINE

% Lines 32-43: Conditional author block
\ifanonymous
  % ANONYMOUS VERSION - No author information for blind review
\else
  % IDENTIFIED VERSION - Full author information for camera-ready
  \author{\IEEEauthorblockN{Omar Choudhry}
  ...
  }
\fi
```

**To switch modes:** Simply change line 12:
- For blind review: `\anonymoustrue`
- For camera-ready: `\anonymousfalse`

---

## Submission Checklist

### For Blind Review Submission (Now)
- [x] Single file with conditional compilation implemented
- [x] `\anonymoustrue` set on line 12
- [ ] Workshop photo saved to `figures/workshop1_photo.pdf`
- [ ] Compiled PDF and verified no author information appears
- [ ] Manually reviewed PDF for any remaining identifying information
- [ ] Checked building names are acceptable (or anonymized)
- [ ] Checked GitHub URL policy for conference

### For Camera-Ready Submission (After Acceptance)
- [ ] Change line 12 to `\anonymousfalse`
- [ ] Recompile and verify author information appears
- [ ] Submit final version with full attribution

---

## Advantages of Single-File Approach

1. **Simplicity:** One file to maintain, not multiple versions
2. **Easy toggle:** Change one line to switch modes
3. **No file management:** No copying between files
4. **Version control friendly:** Single source of truth
5. **Less error-prone:** Can't accidentally compile wrong version

---

## Important Notes

1. **ONLY edit `conference_101719.tex`** - this is your single source file
2. **To switch modes:** Just change line 12 (`\anonymoustrue` ↔ `\anonymousfalse`)
3. **Before submission:** Verify the toggle is set correctly for your needs
4. **Backup files:** Keep for reference, but NOT needed for compilation

---

## Version History

| Date | Version | File | Status |
|------|---------|------|--------|
| Nov 15, 2025 | Original | conference_101719.tex | Created with author info |
| Nov 15, 2025 | Anonymous | conference_101719_anonymous.tex | Generated via script |
| Nov 15, 2025 | **Single-File** | conference_101719.tex | **Now uses conditional compilation** |

---

**Status:** ✅ Ready for submission with single-file conditional compilation
**Current mode:** Anonymous (`\anonymoustrue` on line 12)
**To toggle:** Edit line 12 of conference_101719.tex

