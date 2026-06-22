## Enhanced Data Extraction Template

### Recommended Comprehensive Template:

```excel
ESSENTIAL ADDITIONS:
Study_ID | First_Author | Year | Country | Design | 
Sample_Size_Total | N_Adult_Surgeons | N_Pediatric_Surgeons | 
N_Adult_Patients | N_Pediatric_Patients |
Procedure_Type | Procedure_Specific | Case_Complexity |
Primary_Outcome | Primary_Outcome_Measure | Primary_Result | Primary_p_value | Primary_Effect_Size | Primary_CI |
Secondary_Outcomes | Secondary_Results |
Complications_Adult | Complications_Pediatric | 
Mortality_Adult | Mortality_Pediatric |
Operative_Time_Adult | Operative_Time_Pediatric |
Experience_Level_Adult | Experience_Level_Pediatric |
Training_Background | Board_Certification |
Statistical_Method | Adjustment_Variables | Risk_Adjustment |
Quality_Score | Risk_of_Bias | Limitations |
Funding_Source | Conflicts_of_Interest |
Key_Conclusions | Notes
```

### Critical Fields to Add - Grouped by Category:

#### **Study Identification**
- `First_Author` - Easier reference than Study_ID alone
- `Journal` - Source credibility assessment
- `DOI` - For easy retrieval

#### **Population Details**
- `N_Adult_Patients` / `N_Pediatric_Patients` - Separate from surgeon numbers
- `Patient_Age_Range` - Important confounder
- `Inclusion_Criteria` / `Exclusion_Criteria` - Understand population selection

#### **Surgeon Characteristics** (CRITICAL for your research question)
- `Experience_Level_Adult` - Years in practice, case volumes
- `Experience_Level_Pediatric` - Years in practice, case volumes  
- `Training_Background` - Where trained, fellowship details
- `Board_Certification` - Specialty boards held
- `Annual_Case_Volume` - High vs low volume surgeons

#### **Procedure Details**
- `Procedure_Specific` - Exact operation (e.g., "laparoscopic appendectomy")
- `Case_Complexity` - Simple/moderate/complex or scoring system used
- `Emergency_vs_Elective` - Different skill requirements
- `Laparoscopic_vs_Open` - Technical approach

#### **Outcome Measurements**
- `Primary_Outcome_Measure` - How measured (e.g., "30-day mortality")
- `Primary_CI` - Confidence intervals (95% CI: x-y)
- `Secondary_Outcomes` - List all
- `Technical_Skill_Assessment` - If any (OSATS, GEARS scores)
- `Follow_up_Duration` - For complication tracking

#### **Specific Surgical Outcomes**
- `Conversion_Rate` - For minimally invasive procedures
- `Blood_Loss` - Adult vs pediatric
- `Length_of_Stay` - Adult vs pediatric
- `Readmission_Rate` - 30-day, 90-day
- `Reoperation_Rate` - Important quality metric

#### **Statistical/Methodological**
- `Adjustment_Variables` - What they controlled for
- `Matching_Method` - If propensity matched
- `Power_Calculation` - Was study adequately powered?
- `Missing_Data_Handling` - Important for bias assessment

#### **Quality Assessment**
- `Selection_Bias` - High/moderate/low
- `Performance_Bias` - Blinding issues
- `Detection_Bias` - Outcome assessment
- `Attrition_Bias` - Loss to follow-up
- `Reporting_Bias` - Selective reporting

### Priority Fields Based on Your Research Question:

**MUST HAVE:**
1. **Surgeon experience/volume** - Major confounder
2. **Procedure complexity** - Affects skill requirements
3. **Confidence intervals** - For meta-analysis
4. **Adjustment variables** - Understanding confounding
5. **Specific outcome measurements** - For comparison across studies

**SHOULD HAVE:**
1. **Patient outcomes separate from surgeon numbers**
2. **Training background**
3. **Multiple outcome types** (technical, clinical, patient-reported)
4. **Emergency vs elective**

### Data Extraction Tips:

1. **Create dropdown menus** for standardized entries:
   - Design: RCT/Prospective Cohort/Retrospective Cohort/Cross-sectional/Case-control
   - Quality: High/Moderate/Low
   - Complexity: Simple/Moderate/Complex

2. **Use consistent units**:
   - OR time in minutes
   - Blood loss in mL
   - LOS in days

3. **Code missing data consistently**:
   - NR = Not reported
   - NA = Not applicable
   - NC = Not calculated

4. **Add a "Page_Number" field** for each data point for easy verification

### Final Recommendation:

Start with the **Recommeneded Comprehensive** template and add fields as needed when you encounter papers with additional relevant data. It's easier to add columns than to extract everything upfront for fields that may remain empty.
