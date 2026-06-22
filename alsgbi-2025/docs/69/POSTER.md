## Research Question
**Do adult surgeons demonstrate superior technical skill and clinical outcomes compared to paediatric surgeons when performing comparable surgical procedures?**

---

## PICO
- **Population (P):** Board‑certified / consultant‑level surgeons
- **Intervention (I):** Adult surgery specialties
- **Comparator (C):** Paediatric surgery specialties
- **Outcomes (O):**
  - Success rates in complex procedures
  - Surgical errors / complications
  - Technical skill metrics (eg, OSATS/GEARS, video analysis)

---

## Anticipated Challenges & Mitigation
| Challenge | Mitigation |
|---|---|
| Limited direct comparison studies | Focus on crossover procedures performed by both groups (eg, appendectomy, selected hernias, adolescent trauma) |
| Confounding (case complexity, age effects) | Prioritise risk‑adjusted studies (propensity matching, standardised complexity scoring) |
| Variable definitions of "skill" | Apply a hierarchy of outcome measures (Tier 1–4) and standardise extraction variables |
| Publication bias toward specialty journals | Search both general surgery and paediatric surgery journals explicitly |

**Outcome hierarchy for synthesis**
- **Tier 1:** Risk‑adjusted mortality / morbidity
- **Tier 2:** Complication and conversion rates
- **Tier 3:** Operative time, technical scores (OSATS/GEARS)
- **Tier 4:** Surrogates (length of stay, readmission)

---

## Database‑Specific Search Strategies (2020–2025 focus)

### PubMed
```text
(( ("Surgeons"[Mesh] OR "General Surgery"[Mesh] OR "adult surgeon*"[tiab])
  AND ("Pediatrics"[Mesh] OR "pediatric surgeon*"[tiab] OR "paediatric surgeon*"[tiab]) )
 AND ( ("Clinical Competence"[Mesh] OR "Professional Competence"[Mesh]
        OR "surgical skill*"[tiab] OR "technical skill*"[tiab] OR "operative skill*"[tiab])
       OR ("Postoperative Complications"[Mesh] OR "Medical Errors"[Mesh]
           OR "Treatment Outcome"[Mesh] OR "surgical error*"[tiab] OR "surgical mistake*"[tiab]
           OR "complication rate*"[tiab] OR "success rate*"[tiab] OR "mortality"[tiab] OR "morbidity"[tiab]) )
 AND ("comparative study"[pt] OR "cross-sectional studies"[Mesh] OR "cohort studies"[Mesh]
      OR compar*[tiab] OR versus[tiab] OR "vs"[tiab]))
```
**Yield:** 174 → **57** (limited to 2020–2025)

### Cochrane Library
```text
(adult surgeon* OR general surgeon*) AND (pediatric surgeon* OR paediatric surgeon*)
AND (skill* OR competence OR performance OR error* OR complication* OR outcome*)
```
**Yield:** 4 → **2** (2020–2025)

### Scopus
```text
TITLE-ABS-KEY ( ("adult surgeon*" OR "general surgeon*") AND ("pediatric surgeon*" OR "paediatric surgeon*")
AND ("surgical skill*" OR "technical skill*" OR "operative performance" OR "surgical error*" OR "complication*" OR "success rate*" OR "patient outcome*")
AND (compar* OR versus OR "cross-sectional" OR cohort) ) AND PUBYEAR > 1999
```
**Yield:** 42 → **9** (2020–2025)

### Ovid (Medline/Embase syntax example)
```text
((adult surgeon* or general surgeon*) and (pediatric surgeon* or paediatric surgeon*) and
(surgical skill* or technical skill* or operative skill* or (surgical error* or complication* or success rate* or mortality)) and
(compar* or versus or cross-sectional or cohort)).ti,ab,kw. and (2000*:202*) .yr.
```
**Embase:** 37 → **10** (2020–2025)  
**Medline:** 31 → **9** (2020–2025)

### Web of Science
```text
TS=(("adult surgeon*" OR "general surgeon*") AND ("pediatric surgeon*" OR "paediatric surgeon*")
AND ("surgical skill*" OR "technical skill*" OR "operative skill*" OR "surgical error*" OR complication* OR "success rate*")
AND (compar* OR versus OR "cross-sectional" OR cohort))
```
**Yield:** 31 → **7** (2020–2025)

### Google Scholar (hand‑screened)
```text
"adult surgeons" "pediatric surgeons" (comparison OR versus) (skill OR complications OR outcomes) –simulation
```
**Yield:** 284 → 112 (2020–2025) → **68** (Title/Abstract) → **67** (after duplicate removal)

### De‑duplication snapshot
**Total across DBs:** 94 → **69** (**25** duplicates removed)

---

## Screening Results (Updated 2025-09-02)

### Combined Database Screening
**Total papers screened:** 149
- **Zotero (combined databases):** 68 papers
- **Google Scholar:** 68 papers  
- **Extra (manually added):** 13 papers

### Inclusion Results
**Papers included for full-text review:** 17 (11.4%)
- Zotero: 12/68 (17.6%)
- Google Scholar: 2/68 (2.9%)
- Extra: 3/13 (23.1%)
- **After deduplication:** 15 unique papers

### Exclusion Analysis
**Total excluded:** 132 papers (88.6%)

**Primary exclusion reasons:**
1. **No full text available** (11_Exclude_NoFT): 57 papers (43.2%)
2. **Single specialty/no comparison** (2_Exclude_SC): 46 papers (34.8%)
3. **Not relevant** (6_Exclude_NR): 27 papers (20.5%)
4. **Outside date range** (8_Exclude_Date): 10 papers (7.6%)
5. **Trainees/residents only** (3_Exclude_TR): 7 papers (5.3%)

### Key Included Studies
Papers comparing adult/general vs pediatric surgeons:
- Appendectomy outcomes (multiple studies)
- Laparoscopic cholecystectomy in children
- Pediatric trauma management
- Complex hernia repairs in adolescents

---

## Quality/Risk of Bias Tools
- **ROBINS‑I** (non‑randomised studies)
- **Newcastle–Ottawa Scale** (cohort studies)
- **STROBE** checklist (observational studies)
- **GRADE** for certainty of evidence and synthesis rating

---

## Data Synthesis Plan
- **Primary:** Narrative synthesis grouped by:
  - Procedure type (eg, appendectomy, hernia, trauma)
  - Outcome tier (T1–T4)
- **Meta‑analysis** (if ≥3 studies share outcome & design):
  - Random‑effects model; compute pooled effect; report **I²** for heterogeneity
  - Tools: **RevMan** or **R (metafor)**

---

## Important Points To Mention

1. We could compare with simulators or trainees, but that would be a different question. Important is there are various assumptions we can make for different reasons (e.g., adult surgeons have more experience, paediatric surgeons have more specific training). We are not testing these assumptions directly but looking for evidence that they translate into measurable differences in outcomes.
2. We are focusing on board-certified/consultant-level surgeons to avoid confounding by trainee experience and processes. It also guarantees the inclusion of surgeons who have completed formal training in their specialty and can perform complex procedures independently.
3. We are including both direct comparisons (same procedure by both groups) and indirect comparisons (different procedures with similar complexity) to maximise the evidence base, but will prioritise direct comparisons in synthesis.
4. Meta-analysis includes 15 studies from 7 countries across 4 continents, representing diverse healthcare systems and >3.8 million patients, strengthening the generalizability of findings.
