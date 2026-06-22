# Correlation and Predictive Analysis Report

**Generated**: 2026-01-22 16:29:05

---

# Correlation Analysis: Satisfaction → Application Likelihood

## Overall Satisfaction → Leeds CS Application

- **Spearman correlation**: 0.039
- **p-value**: 0.7377
- **Significance**: No (p < 0.05)
- **Interpretation**: No significant relationship

## Individual Session Ratings → Leeds CS Application

| Session | Correlation | p-value | Significant |
|---------|-------------|---------|-------------|
| Group work/ practical activity | 0.200 | 0.0805 | No |
| Ambassador Q&A | 0.162 | 0.1591 | No |
| Presenting/ sharing work | 0.085 | 0.4632 | No |
| Campus Tour | 0.075 | 0.5149 | No |
| Overall | 0.039 | 0.7377 | No |

# Correlation Analysis: Learning Outcomes → Application Likelihood

## Learning Outcomes → Leeds CS Application

| Learning Outcome | Correlation | p-value | Significant |
|------------------|-------------|---------|-------------|
| AI | 0.279 | 0.0140 | Yes |
| a hackathon event | 0.236 | 0.0389 | Yes |
| computer science courses at Leeds | 0.234 | 0.0404 | Yes |
| working creatively | 0.211 | 0.0655 | No |
| The University of Leeds campus | 0.138 | 0.2319 | No |
| using Canva/ Figma/ Powerpoint/ GenAI Tools | 0.060 | 0.6042 | No |

**Interpretation**: Positive correlations suggest that students who gained these learning outcomes are more likely to apply to Leeds CS.

# Predictive Analysis: Which Sessions Drive Overall Satisfaction?

| Session | Correlation with Overall | p-value | Significant |
|---------|--------------------------|---------|-------------|
| Presenting/ sharing work | 0.505 | 0.0000 | Yes |
| Group work/ practical activity | 0.439 | 0.0001 | Yes |
| Ambassador Q&A | 0.434 | 0.0001 | Yes |
| Campus Tour | 0.291 | 0.0104 | Yes |

**Key Finding**: Sessions with highest correlation are strongest predictors of overall satisfaction.

# Correlation Analysis: Tool Confidence → Creative Confidence

- **Spearman correlation**: 0.314
- **p-value**: 0.0054
- **Significance**: Yes
- **Sample size**: 77

**Interpretation**: Moderate positive relationship between tool confidence and creative confidence.

# Correlation Analysis: AI Understanding → CS Degree Interest

## AI Understanding → General CS Degree Application

- **Correlation**: 0.100
- **p-value**: 0.3887
- **Significant**: No

## AI Understanding → Leeds CS Application

- **Correlation**: 0.279
- **p-value**: 0.0140
- **Significant**: Yes

# Comprehensive Predictive Factors for Leeds CS Application

## All Factors Ranked by Correlation Strength

| Factor | Correlation | p-value | Significant |
|--------|-------------|---------|-------------|
| AI | +0.279 | 0.0140 | Yes |
| a hackathon event | +0.236 | 0.0389 | Yes |
| computer science courses at Leeds | +0.234 | 0.0404 | Yes |
| working creatively | +0.211 | 0.0655 | No |
| Group work/ practical activity | +0.200 | 0.0805 | No |
| Ambassador Q&A | +0.162 | 0.1591 | No |
| The University of Leeds campus | +0.138 | 0.2319 | No |
| Presenting/ sharing work | +0.085 | 0.4632 | No |
| Campus Tour | +0.075 | 0.5149 | No |
| using Canva/ Figma/ Powerpoint/ GenAI Tools | +0.060 | 0.6042 | No |
| Overall | +0.039 | 0.7377 | No |

## Top 5 Positive Predictors

1. **AI** (r = 0.279, p = 0.0140)
2. **a hackathon event** (r = 0.236, p = 0.0389)
3. **computer science courses at Leeds** (r = 0.234, p = 0.0404)
4. **working creatively** (r = 0.211, p = 0.0655)
5. **Group work/ practical activity** (r = 0.200, p = 0.0805)

