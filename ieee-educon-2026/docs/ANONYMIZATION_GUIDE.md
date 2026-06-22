# Paper Anonymization Guide

**Purpose:** Anonymize the conference paper for blind review submission by removing author and institutional identifying information.

---

## ⚠️ CURRENT STATUS

**The paper is ALREADY ANONYMIZED:**
- `conference_101719.tex` is currently the **anonymous version**
- `conference_101719_identified.tex` contains the original with author info
- Ready for blind review submission

**See `PAPER_STATUS.md` for version control information.**

---

## Quick Start

### Option 1: Shell Script (Simple)

```bash
cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE EDUCON 2026"
./anonymize.sh
```

### Option 2: Python Script (Detailed Reporting)

```bash
cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE EDUCON 2026"
python scripts/anonymize_paper.py
```

Both create: `conference_101719_anonymous.tex`

---

## What Gets Anonymized

### Author Information
- ✅ **Name:** Omar Choudhry → [Author Name Withheld for Review]
- ✅ **Email:** O.Choudhry@leeds.ac.uk → [Email Withheld for Review]
- ✅ **ORCID:** 0000-0003-4434-3550 → [Withheld for Review]

### Institutional Information
- ✅ **University:** University of Leeds → [Institution Withheld for Review]
- ✅ **Location:** Leeds, United Kingdom → [Location Withheld for Review]
- ✅ **City:** All "Leeds" references → [institution]
- ✅ **AI Society:** Leeds AI Society → [Institution] AI Society

### Other
- ✅ **Acknowledgments:** Adjusted to plural "authors" for anonymity

---

## What Is NOT Anonymized (Requires Manual Review)

### Building Names in Table I
Table I contains specific building names that might be identifying:
- "Sir William Henry Bragg Building"
- "Clarendon Building GR.07"

**Recommendation:** Replace with generic names like:
- "Building A"
- "Building B, Room GR.07"

**How to fix:**
```bash
# After running anonymization, edit conference_101719_anonymous.tex
# and replace building names in Table I (sections/table1_logistics.tex reference)
```

### GitHub Repository
The GitHub URL contains author username:
- `https://github.com/omariosc/aisoc-workshops`

**Options:**
1. **Keep it:** If anonymous repository is acceptable for your conference
2. **Remove citation:** Comment out the `\cite{choudhry2025aisoc}` and URL
3. **Create anonymous link:** Use a service like Anonymous GitHub or OSF

**To anonymize GitHub reference:**
Uncomment lines in `scripts/anonymize_paper.py`:
```python
# Uncomment these lines:
(r'https://github\.com/omariosc/aisoc-workshops',
 '[Repository URL Withheld for Review]', 'GitHub repository'),
```

### Self-Citations
Check `references.bib` for:
- Self-citations that might identify you
- Workshop materials citation

**Action:** Remove or anonymize these in the anonymous version.

---

## Step-by-Step Process

### 1. Run Anonymization Script

**Python version (recommended):**
```bash
cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE EDUCON 2026"
python scripts/anonymize_paper.py
```

**Shell version:**
```bash
./anonymize.sh
```

### 2. Review Output

Open `conference_101719_anonymous.tex` and check:

**Author Block (lines ~30-40):**
```latex
\author{\IEEEauthorblockN{[Author Name Withheld for Review]}
\IEEEauthorblockA{\textit{School of Computer Science} \\
\textit{[Institution Withheld for Review]}\\
[Location Withheld for Review] \\
[Email Withheld for Review] \\
ORCID: [Withheld for Review]}
}
```

**Acknowledgments (near end):**
```latex
\section*{Acknowledgment}
The authors thank the AI Society organizing team...
```

### 3. Manual Edits (If Needed)

**Building Names in Table I:**
Create anonymized version of `sections/table1_logistics.tex`:

```bash
cp sections/table1_logistics.tex sections/table1_logistics_anonymous.tex
```

Edit `sections/table1_logistics_anonymous.tex`:
```latex
% Change:
Sir William Henry Bragg Building → Building A
Clarendon Building GR.07 → Building B, Room GR.07
Clarendon GR.07 + Online → Building B + Online
```

Then in `conference_101719_anonymous.tex`, update the input:
```latex
% OLD:
\input{sections/table1_logistics}

% NEW:
\input{sections/table1_logistics_anonymous}
```

**GitHub Repository (Optional):**
Either remove or replace with:
```latex
% Remove citation
Materials were made openly available online [repository details withheld for review].

% Or keep generic:
Materials were made openly available on GitHub.
```

### 4. Compile Anonymous Version

```bash
pdflatex conference_101719_anonymous.tex
bibtex conference_101719_anonymous
pdflatex conference_101719_anonymous.tex
pdflatex conference_101719_anonymous.tex
```

### 5. Final Check

Review `conference_101719_anonymous.pdf` for any remaining identifying information:

**Checklist:**
- [ ] No author name appears
- [ ] No email appears
- [ ] No ORCID appears
- [ ] No "University of Leeds" appears
- [ ] No "Leeds" appears (except possibly in building names if not anonymized)
- [ ] GitHub URL anonymized or removed (if required)
- [ ] Building names anonymized (if required)
- [ ] Acknowledgments don't identify institution
- [ ] Figures don't contain identifying information
- [ ] No self-citations that reveal identity

---

## Conference-Specific Considerations

### IEEE EDUCON 2026

**Blind Review Policy:** Check the conference website for specific requirements
- Some conferences allow institutional affiliation
- Some require complete anonymization
- Some allow GitHub repositories if anonymized

**If in doubt:** Anonymize everything that could identify you.

---

## Troubleshooting

### Script Not Found
```bash
# Make sure you're in the right directory
cd "/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/IEEE EDUCON 2026"

# Make scripts executable
chmod +x anonymize.sh
chmod +x scripts/anonymize_paper.py
```

### Python Script Error
```bash
# Use system Python
python3 scripts/anonymize_paper.py

# Or activate virtual environment
source .venv/bin/activate
python scripts/anonymize_paper.py
```

### LaTeX Compilation Errors
If anonymization breaks compilation:
1. Check for unclosed brackets in replacements
2. Ensure all `\input{}` paths are correct
3. Check for special characters in replacement text

---

## Additional Anonymization Options

### Further Anonymization

If you need to anonymize more aggressively:

**Edit `scripts/anonymize_paper.py` and add:**
```python
# Remove specific workshop dates
(r'Tue 28 Jan', '[Date 1]', 'Workshop dates'),
(r'Sat 15 Feb', '[Date 2]', 'Workshop dates'),
# ... etc

# Remove room numbers
(r'GR\.07', '[Room]', 'Room numbers'),

# Anonymize student population
(r'300\+ memberships', '[X] memberships', 'Membership count'),
```

### Selective Anonymization

To keep some information (e.g., institution type):
```python
# Instead of:
(r'University of Leeds', '[Institution Withheld for Review]', ...),

# Use:
(r'University of Leeds', 'A large research-intensive UK university', ...),
```

---

## After Review

Once review is complete and paper is accepted:

1. **Use original file:** Submit camera-ready version using `conference_101719.tex` (not anonymous)
2. **Keep anonymous version:** Archive for records
3. **Update repository:** Make workshop materials public if not already

---

## Files Created

After running anonymization:

```
conference_101719_anonymous.tex         # Main anonymous paper
conference_101719_anonymous.aux         # LaTeX auxiliary (after compilation)
conference_101719_anonymous.bbl         # Bibliography (after bibtex)
conference_101719_anonymous.pdf         # Final anonymous PDF
```

**Note:** You may also want to create:
```
sections/table1_logistics_anonymous.tex  # Anonymized table (if needed)
```

---

## Quick Command Reference

```bash
# Anonymize (Python - recommended)
python scripts/anonymize_paper.py

# Anonymize (Shell)
./anonymize.sh

# Compile anonymous version
pdflatex conference_101719_anonymous.tex
bibtex conference_101719_anonymous
pdflatex conference_101719_anonymous.tex
pdflatex conference_101719_anonymous.tex

# View PDF
open conference_101719_anonymous.pdf

# Search for identifying info
grep -i "leeds\|omar\|choudhry" conference_101719_anonymous.tex
grep -i "0000-0003-4434-3550" conference_101719_anonymous.tex
```

---

**Created:** November 15, 2025
**Purpose:** Guide for anonymizing paper for blind review submission
**Conference:** IEEE EDUCON 2026
