================================================================================
IEEE EDUCON 2026 - SUBMISSION INSTRUCTIONS
================================================================================

MAIN FILE: conference_101719.tex (SINGLE FILE WITH TOGGLE)

================================================================================
ANONYMOUS VS IDENTIFIED MODE
================================================================================

This paper uses a SINGLE LaTeX file with a simple toggle at the top:

   Line 12: \anonymoustrue     (anonymous for blind review)
   Line 12: \anonymousfalse    (identified for camera-ready)

CURRENT MODE: \anonymoustrue (ANONYMOUS - ready for blind review)

================================================================================
TO COMPILE FOR SUBMISSION:
================================================================================

1. Verify line 12 of conference_101719.tex shows:
   \anonymoustrue

2. Save workshop photo to: figures/workshop1_photo.pdf

3. Compile:
   pdflatex conference_101719.tex
   bibtex conference_101719
   pdflatex conference_101719.tex
   pdflatex conference_101719.tex

4. Review: conference_101719.pdf

5. Submit anonymous PDF to IEEE EDUCON 2026

================================================================================
WHAT IS ANONYMIZED IN ANONYMOUS MODE:
================================================================================

When \anonymoustrue is set:
- Author block is completely removed (no author information shown)
- Paper appears with title only, no author/affiliation

When \anonymousfalse is set:
- Full author information appears:
  * Omar Choudhry
  * School of Computer Science
  * University of Leeds
  * O.Choudhry@leeds.ac.uk
  * ORCID: 0000-0003-4434-3550

================================================================================
AFTER ACCEPTANCE - CAMERA-READY:
================================================================================

1. Edit conference_101719.tex line 12:
   Change: \anonymoustrue
   To:     \anonymousfalse

2. Recompile:
   pdflatex conference_101719.tex
   bibtex conference_101719
   pdflatex conference_101719.tex
   pdflatex conference_101719.tex

3. Submit identified version with full author information

================================================================================
MANUAL REVIEW ITEMS (Optional):
================================================================================

Before submitting, check if these need anonymization per conference policy:

1. Building names in Table I:
   - "Sir William Henry Bragg Building"
   - "Clarendon Building GR.07"

   (May be acceptable or replace with "Building A", "Building B")

2. GitHub repository URL:
   - https://github.com/omariosc/aisoc-workshops

   (May need to be removed/anonymized if contains identifying info)

================================================================================
BACKUP FILES:
================================================================================

conference_101719_identified.tex  - Backup copy (full version)
conference_101719_anonymous.tex   - Backup copy (anonymous version)
conference_101719_backup.tex      - Previous main file backup

These are kept for reference but NOT needed for compilation.
Use ONLY conference_101719.tex for all compilation.

================================================================================

