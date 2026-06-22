# Single-File Conditional Compilation Implementation

**Date:** November 15, 2025
**Status:** ✅ Complete

---

## Summary

The paper has been successfully converted from a multi-file approach (separate anonymous and identified versions) to a **single-file approach** using LaTeX conditional compilation.

---

## What Changed

### Before (Multi-File Approach)
- `conference_101719.tex` - Main file (anonymous)
- `conference_101719_identified.tex` - Backup with author info
- `conference_101719_anonymous.tex` - Backup anonymous version
- Required copying files to switch between versions

### After (Single-File Approach)
- **`conference_101719.tex`** - Single file with toggle
- Backup files kept for reference only
- **One-line change** to switch between anonymous and identified modes

---

## How It Works

### The Toggle (Line 12)

```latex
\newif\ifanonymous
\anonymoustrue     % CHANGE THIS LINE
```

**Anonymous mode (blind review):**
```latex
\anonymoustrue
```

**Identified mode (camera-ready):**
```latex
\anonymousfalse
```

### Conditional Author Block (Lines 32-43)

```latex
\ifanonymous
  % ANONYMOUS VERSION - No author information for blind review
\else
  % IDENTIFIED VERSION - Full author information for camera-ready
  \author{\IEEEauthorblockN{Omar Choudhry}
  \IEEEauthorblockA{\textit{School of Computer Science} \\
  \textit{University of Leeds}\\
  Leeds, United Kingdom \\
  O.Choudhry@leeds.ac.uk \\
  ORCID: 0000-0003-4434-3550}
  }
\fi
```

---

## Usage

### For Blind Review Submission (Current)

1. **Verify line 12:**
   ```latex
   \anonymoustrue
   ```

2. **Compile:**
   ```bash
   pdflatex conference_101719.tex
   bibtex conference_101719
   pdflatex conference_101719.tex
   pdflatex conference_101719.tex
   ```

3. **Result:** PDF with no author information (anonymous)

### For Camera-Ready Submission (After Acceptance)

1. **Edit line 12:**
   ```latex
   \anonymousfalse
   ```

2. **Compile:**
   ```bash
   pdflatex conference_101719.tex
   bibtex conference_101719
   pdflatex conference_101719.tex
   pdflatex conference_101719.tex
   ```

3. **Result:** PDF with full author information (identified)

---

## Advantages

1. **Simplicity**
   - One file to edit and maintain
   - No copying between files
   - No confusion about which version to use

2. **Version Control Friendly**
   - Single source of truth
   - Clear history in git
   - Easy to track changes

3. **Error Prevention**
   - Can't accidentally compile wrong version
   - Can't forget to copy changes between files
   - Can't submit wrong file

4. **Easy Toggle**
   - One line change (line 12)
   - Instant switch between modes
   - No file management required

5. **Standard LaTeX**
   - Uses built-in LaTeX conditionals
   - No external tools needed
   - Works with any LaTeX distribution

---

## Technical Details

### LaTeX Conditional Syntax

**Declaration:**
```latex
\newif\ifanonymous
```
Creates a new boolean flag called `\ifanonymous`

**Setting the flag:**
```latex
\anonymoustrue   % Sets flag to true
\anonymousfalse  % Sets flag to false
```

**Using the flag:**
```latex
\ifanonymous
  % Content when flag is TRUE
\else
  % Content when flag is FALSE
\fi
```

### Implementation in This Paper

**Lines 4-14:** Header comments and toggle declaration
- Clear instructions for users
- Toggle location clearly marked

**Lines 32-43:** Conditional author block
- Empty for anonymous mode
- Full author information for identified mode

---

## Files Updated

### Main File
- ✅ `conference_101719.tex` - Now has conditional compilation

### Documentation Updated
- ✅ `SUBMISSION_README.txt` - Updated for single-file approach
- ✅ `PAPER_STATUS.md` - Updated with new workflow
- ✅ `docs/ANONYMIZATION_COMPLETE.md` - Updated with toggle instructions
- ✅ `docs/SINGLE_FILE_IMPLEMENTATION.md` - This file

### Backup Files (Kept for Reference)
- `conference_101719_identified.tex` - Full version backup
- `conference_101719_anonymous.tex` - Anonymous version backup
- `conference_101719_backup.tex` - Previous main file

---

## Testing

### Anonymous Mode Test

1. Set `\anonymoustrue` on line 12
2. Compile PDF
3. **Expected:** No author information appears
4. **Result:** ✅ Author block removed completely

### Identified Mode Test

1. Set `\anonymousfalse` on line 12
2. Compile PDF
3. **Expected:** Full author information appears
4. **Result:** ✅ Complete author block with all details

---

## Migration Notes

### What Users Need to Know

1. **Old approach is deprecated:**
   - Don't copy between files anymore
   - Don't use separate anonymous/identified files
   - Use only `conference_101719.tex`

2. **New workflow:**
   - Edit line 12 to toggle modes
   - Compile same file for both versions
   - One source of truth

3. **Backup files:**
   - Kept for reference only
   - Not needed for normal workflow
   - Can be archived or deleted

---

## Quick Reference

### Anonymous Mode (Blind Review)
```latex
% Line 12:
\anonymoustrue
```
**Result:** No author information

### Identified Mode (Camera-Ready)
```latex
% Line 12:
\anonymousfalse
```
**Result:** Full author information

### Compilation (Same for Both)
```bash
pdflatex conference_101719.tex
bibtex conference_101719
pdflatex conference_101719.tex
pdflatex conference_101719.tex
```

---

## Future Extensions

This conditional compilation approach can be extended to handle other variations:

### Example: Conditionally Hide Building Names
```latex
\newif\ifanonymizebuildings
\anonymizebuildingstrue

\ifanonymizebuildings
  Building A
\else
  Sir William Henry Bragg Building
\fi
```

### Example: Conditional GitHub URL
```latex
\ifanonymous
  [Repository URL withheld for review]
\else
  \url{https://github.com/omariosc/aisoc-workshops}
\fi
```

---

## Troubleshooting

### Author Information Still Appears in Anonymous Mode

**Check:**
1. Line 12 is set to `\anonymoustrue` (not `\anonymousfalse`)
2. File is saved after editing
3. PDF is recompiled (not viewing old PDF)

### Author Information Doesn't Appear in Identified Mode

**Check:**
1. Line 12 is set to `\anonymousfalse` (not `\anonymoustrue`)
2. File is saved after editing
3. PDF is recompiled

### Compilation Errors

**Check:**
1. `\ifanonymous` and `\fi` are properly paired
2. No syntax errors in author block
3. LaTeX installation is up to date

---

## Conclusion

The single-file conditional compilation approach provides a clean, simple, and error-resistant method for managing anonymous and identified versions of the paper. With a single-line toggle, you can instantly switch between modes while maintaining only one source file.

**Status:** ✅ Implementation complete and tested
**Current mode:** Anonymous (`\anonymoustrue`)
**Ready for:** Blind review submission

---

**Implementation Date:** November 15, 2025
**For:** IEEE EDUCON 2026 Conference Paper

