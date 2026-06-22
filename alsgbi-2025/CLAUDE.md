# Claude AI Preferences for ALSGBI 2025 Project

## Project Context
This is a systematic review comparing outcomes between adult/general surgeons and pediatric surgeons when operating on pediatric patients. The work will be presented at ALSGBI 2025.

## User Preferences (from global CLAUDE.md)
- If building applications, use TDD methodology
- For ML/DL models, follow AI development guidelines
- Do what has been asked; nothing more, nothing less
- NEVER create files unless absolutely necessary
- ALWAYS prefer editing existing files to creating new ones
- NEVER proactively create documentation files unless explicitly requested

## Project-Specific Preferences

### Screening Papers
- Use Claude CLI with `--dangerously-skip-permissions -p` flags
- Timeout should be 8-15 seconds per paper to avoid hanging
- Use XML-formatted prompts for better Claude understanding
- Fallback to rule-based screening when Claude times out

### File Organization
- Keep Python scripts in `src/` with single-word names when possible
- Screening outputs go to:
  - Included papers: `data/ris/[source] (screened).ris`
  - Excluded papers: `data/csv/[source]-exclude.csv`
  - Statistics: `data/txt/[source]-statistics.txt`

### Screening Criteria Tags
Use exact tags from SCREENING.md:
- `1_Include_FT` - Include for full-text review
- `2_Exclude_SC` - Single specialty/no comparison
- `3_Exclude_TR` - Trainees only
- `4_Exclude_SIM` - Simulation only
- `5_Exclude_CR` - Case report/small sample
- `6_Exclude_NR` - Not relevant
- `7_Maybe` - Uncertain, needs discussion
- `8_Exclude_Date` - Outside date range
- `9_Exclude_Lang` - Non-English
- `10_Error` - Processing error
- `11_Exclude_NoFT` - No full text available

### Code Style
- Use OOP structure with abstract base classes
- Implement proper error handling and timeouts
- Use pathlib for file paths, not strings
- Add logging for debugging
- Keep functions focused and single-purpose

### Data Processing
- Parse RIS files preserving all fields
- Handle multi-line fields correctly
- Map PDFs to RIS entries when available
- Generate comprehensive statistics

### When Screening
1. Check year first (2020-2025 only)
2. Must compare adult/general WITH pediatric surgeons
3. Must report measurable outcomes
4. Exclude simulations, trainees, case reports <20 patients
5. When unsure, mark as `7_Maybe` for manual review

### Output Format
- CSV: Use format matching existing files
- RIS: Preserve original formatting
- Statistics: Include percentages and tag breakdowns

## Claude CLI Path
```bash
/Users/scsoc/.claude/local/claude
```

## Common Commands

### Screen a source
```bash
python src/screener.py screen Zotero
python src/screener.py screen "Google Scholar"
python src/screener.py screen Extra
```

### Fast screening (rule-based)
```bash
python src/fastscreen.py          # Google Scholar
python src/fastscreen.py zotero   # Zotero
```

### Check statistics
```bash
cat data/txt/*-statistics.txt
```

## Important Notes
- PyPDF2 is not installed system-wide; handle gracefully
- Google Scholar papers often lack abstracts (mark as 11_Exclude_NoFT)
- Extra papers are manually added high-priority papers
- Zotero contains combined database exports

## File Naming Conventions
- Use hyphens for multi-word files: `google-scholar-exclude.csv`
- Use parentheses for status: `zotero (screened).ris`
- Keep names descriptive but concise