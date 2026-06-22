# Statistical Tests and Methodology Report

**Generated**: 2026-01-22 16:30:28

---

# Statistical Methodology

## Data Characteristics

- **Sample size**: n = 77
- **Population**: 94 students
- **Response rate**: 81.9%

## Data Types and Scales

### Ordinal Scales

1. **Session Satisfaction** (3-point): Fully (3), Partly (2), Not really (1)
2. **Agreement Scale** (4-point): Strongly agree (4), Agree (3), Disagree (2), Strongly disagree (1)
3. **Likelihood Scale** (4-point): Very likely (4), Quite Likely (3), Not very likely (2), Very unlikely (1)

## Statistical Tests Used

### 1. Spearman Rank Correlation
- **Purpose**: Measure monotonic relationships between ordinal variables
- **Assumption**: Ordinal data, monotonic relationship
- **Interpretation**: ρ ranges from -1 to +1; values near 0 indicate weak relationship

### 2. Mann-Whitney U Test
- **Purpose**: Compare two independent groups (winning teams vs others)
- **Assumption**: Independent samples, ordinal data
- **Alternative**: Two-sided test
- **Significance level**: α = 0.05

### 3. Kruskal-Wallis H Test
- **Purpose**: Compare three or more independent groups (schools)
- **Assumption**: Independent samples, ordinal data
- **Significance level**: α = 0.05

### 4. Chi-Square Test of Independence
- **Purpose**: Test association between categorical variables
- **Assumption**: Expected frequencies ≥ 5 in most cells
- **Significance level**: α = 0.05

## Effect Sizes

### Cohen's d
- **Small effect**: |d| = 0.2
- **Medium effect**: |d| = 0.5
- **Large effect**: |d| = 0.8

### Cramér's V
- **Small effect**: V = 0.1
- **Medium effect**: V = 0.3
- **Large effect**: V = 0.5

## Confidence Intervals
- **Level**: 95% (α = 0.05)
- **Method for means**: t-distribution
- **Method for proportions**: Wilson score interval

## Limitations

1. **Sample size**: Small sample sizes for some subgroups may limit statistical power
2. **Non-response bias**: 82% response rate; non-respondents may differ systematically
3. **Ordinal scales**: Treated as continuous for some calculations (means, correlations)
4. **Multiple comparisons**: Multiple statistical tests increase Type I error risk
5. **Self-reported data**: Subject to social desirability bias

# Statistical Tests: Winning Teams vs Others

- **Winning teams**: n = 11
- **Other teams**: n = 66

## Overall Satisfaction

**Mann-Whitney U Test**:
- U-statistic: 479.00
- p-value: 0.0444
- Significant (α=0.05): Yes
- Cohen's d: 0.662
- Effect size: medium

**Winning teams**: Mean = 2.91, 95% CI = [2.71, 3.11]
**Other teams**: Mean = 2.58, 95% CI = [2.45, 2.71]

## Learning Outcomes

| Learning Outcome | U-stat | p-value | Sig. | Cohen's d |
|------------------|--------|---------|------|------------|
| working creatively | 546.50 | 0.0027 | Yes | 0.993 |
| computer science courses at Leeds | 525.50 | 0.0053 | Yes | 0.889 |
| AI | 507.00 | 0.0204 | Yes | 0.690 |
| a hackathon event | 490.50 | 0.0337 | Yes | 0.704 |
| using Canva/ Figma/ Powerpoint/ GenAI Tools | 452.00 | 0.1500 | No | 0.406 |
| The University of Leeds campus | 385.50 | 0.7144 | No | 0.055 |

# Statistical Tests: Differences Across Schools

**Testing differences across 6 major schools (n ≥ 5)**

## Overall Satisfaction Across Schools

**Kruskal-Wallis H Test**:
- H-statistic: 3.21
- p-value: 0.6672
- Significant (α=0.05): No

**Interpretation**: No significant differences in satisfaction across schools.

## Leeds CS Application Likelihood Across Schools

**Kruskal-Wallis H Test**:
- H-statistic: 1.91
- p-value: 0.8616
- Significant (α=0.05): No

# Chi-Square Tests for Categorical Associations

## School Type vs Satisfaction Level

**Contingency Table**:

| School_Type        |   Fully |   Not really |   Partly |
|:-------------------|--------:|-------------:|---------:|
| Other              |      32 |            1 |       13 |
| Sixth Form College |      11 |            0 |        7 |
| Specialist Maths   |       6 |            0 |        7 |

**Chi-Square Test**:
- χ² = 3.56
- p-value = 0.4687
- Degrees of freedom = 4
- Significant (α=0.05): No

- Cramér's V = 0.152

# Confidence Intervals for Key Metrics

## Overall Satisfaction (1-3 scale)

- **Mean**: 2.623
- **95% CI**: [2.507, 2.740]
- **Sample size**: 77

## Leeds CS Application Likelihood (1-4 scale)

- **Mean**: 2.312
- **95% CI**: [2.123, 2.500]
- **Sample size**: 77

**Proportion 'Likely' to Apply (Very likely + Quite Likely)**:
- **Proportion**: 0.390 (39.0%)
- **95% CI**: [0.288, 0.501] or [28.8%, 50.1%]

