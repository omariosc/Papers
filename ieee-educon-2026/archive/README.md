# Archive Directory

This directory contains archived files that are no longer needed for active development but kept for reference.

## Contents

### `backups/` - LaTeX File Backups

Legacy backup files from before implementing single-file conditional compilation:

- `conference_101719_anonymous.tex` - Anonymous version backup (legacy approach)
- `conference_101719_identified.tex` - Identified version backup (legacy approach)
- `conference_101719_backup.tex` - Backup before switching to single-file approach
- `backup.tex` - Early backup file

**Note:** These are no longer needed. The main file (`conference_101719.tex`) now uses conditional compilation with a simple toggle on line 12.

### `old_submissions/` - Original Draft Submission

Early draft submission files (Word/PDF format):

- `Short Paper - Reflections from a Free Workshop Series Teaching Artificial Intelligence to Non-Specialists.docx`
- `Short Paper - Reflections from a Free Workshop Series Teaching Artificial Intelligence to Non-Specialists.pdf`
- Temporary Word file

**Note:** These represent the initial draft before converting to LaTeX for IEEE EDUCON 2026 submission.

---

## Current Active Files

For current work, use:
- **Main paper:** `conference_101719.tex` (in root directory)
- **Toggle:** Line 12 (`\anonymoustrue` or `\anonymousfalse`)
- **Documentation:** `SUBMISSION_README.txt` and `PAPER_STATUS.md`

---

**Last Updated:** November 15, 2025
