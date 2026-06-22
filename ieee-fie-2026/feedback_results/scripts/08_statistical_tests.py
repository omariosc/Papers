"""
Statistical Tests and Validation Script

This script performs rigorous statistical testing:
1. Chi-square tests for categorical associations
2. Mann-Whitney U tests for group comparisons
3. Kruskal-Wallis tests for multi-group comparisons
4. Effect size calculations
5. Confidence intervals
"""

import pandas as pd
import numpy as np
from pathlib import Path
from scipy import stats
from scipy.stats import chi2_contingency, mannwhitneyu, kruskal
import warnings
warnings.filterwarnings('ignore')

# Configuration
INPUT_FILE = Path("feedback_results/data/cleaned_feedback.csv")
OUTPUT_DIR = Path("feedback_results/reports")

# Ordinal encodings
SATISFACTION_SCALE = {'Fully': 3, 'Partly': 2, 'Not really': 1}
AGREEMENT_SCALE = {'Strongly agree': 4, 'Agree': 3, 'Disagree': 2, 'Strongly disagree': 1}
LIKELIHOOD_SCALE = {'Very likely': 4, 'Quite Likely': 3, 'Not very likely': 2, 'Very unlikely': 1}

def load_data():
    """Load and encode data"""
    df = pd.read_csv(INPUT_FILE)

    # Encode columns
    session_cols = ['Overall', 'Group work/ practical activity', 'Presenting/ sharing work',
                    'Campus Tour', 'Ambassador Q&A']
    for col in session_cols:
        if col in df.columns:
            df[f'{col}_encoded'] = df[col].map(SATISFACTION_SCALE)

    learning_cols = [
        'I have a better understanding of computer science courses at Leeds',
        'I am more familiar with a hackathon event',
        'I feel more confident using Canva/ Figma/ Powerpoint/ GenAI Tools',
        'I am more familiar with The University of Leeds campus',
        'I have a better understanding of AI',
        'I feel more confident working creatively'
    ]
    for col in learning_cols:
        if col in df.columns:
            df[f'{col}_encoded'] = df[col].map(AGREEMENT_SCALE)

    likelihood_cols = [
        'apply for a Computer Science degree',
        'apply for a STEM degree using Maths & Physics',
        'apply for a Computer Science degree at the University of Leeds',
        'apply for a STEM degree at the University of Leeds',
        'apply for a Degree Apprenticeship/ alternative option to university'
    ]
    for col in likelihood_cols:
        if col in df.columns:
            df[f'{col}_encoded'] = df[col].map(LIKELIHOOD_SCALE)

    return df

def calculate_cohens_d(group1, group2):
    """Calculate Cohen's d effect size"""
    n1, n2 = len(group1), len(group2)
    var1, var2 = np.var(group1, ddof=1), np.var(group2, ddof=1)

    # Pooled standard deviation
    pooled_std = np.sqrt(((n1 - 1) * var1 + (n2 - 1) * var2) / (n1 + n2 - 2))

    # Cohen's d
    d = (np.mean(group1) - np.mean(group2)) / pooled_std
    return d

def test_winning_teams_differences(df):
    """Test statistical differences between winning teams and others"""
    print("Testing winning teams differences...")

    report = []
    report.append("# Statistical Tests: Winning Teams vs Others\n\n")

    winners = df[df['Is_Winning_Team'] == True]
    others = df[df['Is_Winning_Team'] == False]

    report.append(f"- **Winning teams**: n = {len(winners)}\n")
    report.append(f"- **Other teams**: n = {len(others)}\n\n")

    # Test overall satisfaction
    report.append("## Overall Satisfaction\n\n")
    if 'Overall_encoded' in df.columns:
        winners_scores = winners['Overall_encoded'].dropna()
        others_scores = others['Overall_encoded'].dropna()

        if len(winners_scores) > 0 and len(others_scores) > 0:
            u_stat, p_value = mannwhitneyu(winners_scores, others_scores, alternative='two-sided')
            cohens_d = calculate_cohens_d(winners_scores, others_scores)

            report.append("**Mann-Whitney U Test**:\n")
            report.append(f"- U-statistic: {u_stat:.2f}\n")
            report.append(f"- p-value: {p_value:.4f}\n")
            report.append(f"- Significant (α=0.05): {'Yes' if p_value < 0.05 else 'No'}\n")
            report.append(f"- Cohen's d: {cohens_d:.3f}\n")

            if abs(cohens_d) < 0.2:
                effect = "negligible"
            elif abs(cohens_d) < 0.5:
                effect = "small"
            elif abs(cohens_d) < 0.8:
                effect = "medium"
            else:
                effect = "large"

            report.append(f"- Effect size: {effect}\n\n")

            # Means and CIs
            winners_mean = winners_scores.mean()
            others_mean = others_scores.mean()
            winners_ci = stats.t.interval(0.95, len(winners_scores)-1,
                                         loc=winners_mean,
                                         scale=stats.sem(winners_scores))
            others_ci = stats.t.interval(0.95, len(others_scores)-1,
                                        loc=others_mean,
                                        scale=stats.sem(others_scores))

            report.append(f"**Winning teams**: Mean = {winners_mean:.2f}, 95% CI = [{winners_ci[0]:.2f}, {winners_ci[1]:.2f}]\n")
            report.append(f"**Other teams**: Mean = {others_mean:.2f}, 95% CI = [{others_ci[0]:.2f}, {others_ci[1]:.2f}]\n\n")

    # Test learning outcomes
    report.append("## Learning Outcomes\n\n")
    learning_cols_encoded = [col for col in df.columns if '_encoded' in col and any(x in col for x in ['understanding', 'familiar', 'confident'])]

    learning_test_results = []
    for col in learning_cols_encoded:
        clean_name = col.replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')

        winners_scores = winners[col].dropna()
        others_scores = others[col].dropna()

        if len(winners_scores) > 0 and len(others_scores) > 0:
            u_stat, p_value = mannwhitneyu(winners_scores, others_scores, alternative='two-sided')
            cohens_d = calculate_cohens_d(winners_scores, others_scores)

            learning_test_results.append({
                'Outcome': clean_name,
                'U-statistic': u_stat,
                'p-value': p_value,
                'Significant': 'Yes' if p_value < 0.05 else 'No',
                'Cohens_d': cohens_d
            })

    if learning_test_results:
        results_df = pd.DataFrame(learning_test_results).sort_values('p-value')

        report.append("| Learning Outcome | U-stat | p-value | Sig. | Cohen's d |\n")
        report.append("|------------------|--------|---------|------|------------|\n")
        for _, row in results_df.iterrows():
            report.append(f"| {row['Outcome'][:50]} | {row['U-statistic']:.2f} | {row['p-value']:.4f} | {row['Significant']} | {row['Cohens_d']:.3f} |\n")

        report.append("\n")

    return report

def test_school_differences(df):
    """Test differences across schools using Kruskal-Wallis"""
    print("Testing differences across schools...")

    report = []
    report.append("# Statistical Tests: Differences Across Schools\n\n")

    # Get major schools
    school_counts = df['Name of school/ college'].value_counts()
    major_schools = school_counts[school_counts >= 5].index.tolist()

    report.append(f"**Testing differences across {len(major_schools)} major schools (n ≥ 5)**\n\n")

    # Overall satisfaction
    report.append("## Overall Satisfaction Across Schools\n\n")
    if 'Overall_encoded' in df.columns:
        school_groups = [df[df['Name of school/ college'] == school]['Overall_encoded'].dropna() for school in major_schools]
        school_groups = [g for g in school_groups if len(g) > 0]

        if len(school_groups) >= 3:
            h_stat, p_value = kruskal(*school_groups)

            report.append("**Kruskal-Wallis H Test**:\n")
            report.append(f"- H-statistic: {h_stat:.2f}\n")
            report.append(f"- p-value: {p_value:.4f}\n")
            report.append(f"- Significant (α=0.05): {'Yes' if p_value < 0.05 else 'No'}\n\n")

            if p_value < 0.05:
                report.append("**Interpretation**: There are statistically significant differences in satisfaction across schools.\n\n")
            else:
                report.append("**Interpretation**: No significant differences in satisfaction across schools.\n\n")

    # Application likelihood
    report.append("## Leeds CS Application Likelihood Across Schools\n\n")
    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'
    if leeds_cs_col in df.columns:
        school_groups = [df[df['Name of school/ college'] == school][leeds_cs_col].dropna() for school in major_schools]
        school_groups = [g for g in school_groups if len(g) > 0]

        if len(school_groups) >= 3:
            h_stat, p_value = kruskal(*school_groups)

            report.append("**Kruskal-Wallis H Test**:\n")
            report.append(f"- H-statistic: {h_stat:.2f}\n")
            report.append(f"- p-value: {p_value:.4f}\n")
            report.append(f"- Significant (α=0.05): {'Yes' if p_value < 0.05 else 'No'}\n\n")

    return report

def test_chi_square_associations(df):
    """Test categorical associations using chi-square"""
    print("Testing categorical associations...")

    report = []
    report.append("# Chi-Square Tests for Categorical Associations\n\n")

    # School type vs Overall satisfaction category
    report.append("## School Type vs Satisfaction Level\n\n")

    if 'Overall' in df.columns:
        # Categorize schools
        def categorize_school(school):
            if pd.isna(school):
                return 'Unknown'
            school = str(school).lower()
            if 'mathematics' in school or 'maths' in school or 'lmas' in school:
                return 'Specialist Maths'
            elif 'sixth form college' in school or 'notre dame' in school:
                return 'Sixth Form College'
            else:
                return 'Other'

        df['School_Type'] = df['Name of school/ college'].apply(categorize_school)

        # Create contingency table
        contingency_table = pd.crosstab(df['School_Type'], df['Overall'])

        report.append("**Contingency Table**:\n\n")
        report.append(contingency_table.to_markdown())
        report.append("\n\n")

        # Chi-square test
        chi2, p_value, dof, expected = chi2_contingency(contingency_table)

        report.append(f"**Chi-Square Test**:\n")
        report.append(f"- χ² = {chi2:.2f}\n")
        report.append(f"- p-value = {p_value:.4f}\n")
        report.append(f"- Degrees of freedom = {dof}\n")
        report.append(f"- Significant (α=0.05): {'Yes' if p_value < 0.05 else 'No'}\n\n")

        # Cramér's V (effect size for chi-square)
        n = contingency_table.sum().sum()
        min_dim = min(contingency_table.shape[0], contingency_table.shape[1]) - 1
        cramers_v = np.sqrt(chi2 / (n * min_dim))
        report.append(f"- Cramér's V = {cramers_v:.3f}\n\n")

    return report

def calculate_confidence_intervals(df):
    """Calculate confidence intervals for key metrics"""
    print("Calculating confidence intervals...")

    report = []
    report.append("# Confidence Intervals for Key Metrics\n\n")

    # Overall satisfaction
    report.append("## Overall Satisfaction (1-3 scale)\n\n")
    if 'Overall_encoded' in df.columns:
        data = df['Overall_encoded'].dropna()
        mean = data.mean()
        sem = stats.sem(data)
        ci = stats.t.interval(0.95, len(data)-1, loc=mean, scale=sem)

        report.append(f"- **Mean**: {mean:.3f}\n")
        report.append(f"- **95% CI**: [{ci[0]:.3f}, {ci[1]:.3f}]\n")
        report.append(f"- **Sample size**: {len(data)}\n\n")

    # Leeds CS application likelihood
    report.append("## Leeds CS Application Likelihood (1-4 scale)\n\n")
    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'
    if leeds_cs_col in df.columns:
        data = df[leeds_cs_col].dropna()
        mean = data.mean()
        sem = stats.sem(data)
        ci = stats.t.interval(0.95, len(data)-1, loc=mean, scale=sem)

        report.append(f"- **Mean**: {mean:.3f}\n")
        report.append(f"- **95% CI**: [{ci[0]:.3f}, {ci[1]:.3f}]\n")
        report.append(f"- **Sample size**: {len(data)}\n\n")

        # Proportion "likely" (Very likely + Quite Likely)
        likely_responses = df[df[leeds_cs_col.replace('_encoded', '')].isin(['Very likely', 'Quite Likely'])]
        proportion = len(likely_responses) / len(df[leeds_cs_col.replace('_encoded', '')].dropna())

        # Wilson score interval for proportions
        n = len(df[leeds_cs_col.replace('_encoded', '')].dropna())
        z = 1.96  # 95% CI
        p = proportion
        denominator = 1 + z**2/n
        centre = (p + z**2/(2*n)) / denominator
        adjustment = z * np.sqrt((p*(1-p) + z**2/(4*n))/n) / denominator

        ci_lower = centre - adjustment
        ci_upper = centre + adjustment

        report.append(f"**Proportion 'Likely' to Apply (Very likely + Quite Likely)**:\n")
        report.append(f"- **Proportion**: {proportion:.3f} ({proportion*100:.1f}%)\n")
        report.append(f"- **95% CI**: [{ci_lower:.3f}, {ci_upper:.3f}] or [{ci_lower*100:.1f}%, {ci_upper*100:.1f}%]\n\n")

    return report

def document_methodology(df):
    """Document statistical methodology and decisions"""
    print("Documenting methodology...")

    report = []
    report.append("# Statistical Methodology\n\n")

    report.append("## Data Characteristics\n\n")
    report.append(f"- **Sample size**: n = {len(df)}\n")
    report.append(f"- **Population**: 94 students\n")
    report.append(f"- **Response rate**: {len(df)/94*100:.1f}%\n\n")

    report.append("## Data Types and Scales\n\n")
    report.append("### Ordinal Scales\n\n")
    report.append("1. **Session Satisfaction** (3-point): Fully (3), Partly (2), Not really (1)\n")
    report.append("2. **Agreement Scale** (4-point): Strongly agree (4), Agree (3), Disagree (2), Strongly disagree (1)\n")
    report.append("3. **Likelihood Scale** (4-point): Very likely (4), Quite Likely (3), Not very likely (2), Very unlikely (1)\n\n")

    report.append("## Statistical Tests Used\n\n")
    report.append("### 1. Spearman Rank Correlation\n")
    report.append("- **Purpose**: Measure monotonic relationships between ordinal variables\n")
    report.append("- **Assumption**: Ordinal data, monotonic relationship\n")
    report.append("- **Interpretation**: ρ ranges from -1 to +1; values near 0 indicate weak relationship\n\n")

    report.append("### 2. Mann-Whitney U Test\n")
    report.append("- **Purpose**: Compare two independent groups (winning teams vs others)\n")
    report.append("- **Assumption**: Independent samples, ordinal data\n")
    report.append("- **Alternative**: Two-sided test\n")
    report.append("- **Significance level**: α = 0.05\n\n")

    report.append("### 3. Kruskal-Wallis H Test\n")
    report.append("- **Purpose**: Compare three or more independent groups (schools)\n")
    report.append("- **Assumption**: Independent samples, ordinal data\n")
    report.append("- **Significance level**: α = 0.05\n\n")

    report.append("### 4. Chi-Square Test of Independence\n")
    report.append("- **Purpose**: Test association between categorical variables\n")
    report.append("- **Assumption**: Expected frequencies ≥ 5 in most cells\n")
    report.append("- **Significance level**: α = 0.05\n\n")

    report.append("## Effect Sizes\n\n")
    report.append("### Cohen's d\n")
    report.append("- **Small effect**: |d| = 0.2\n")
    report.append("- **Medium effect**: |d| = 0.5\n")
    report.append("- **Large effect**: |d| = 0.8\n\n")

    report.append("### Cramér's V\n")
    report.append("- **Small effect**: V = 0.1\n")
    report.append("- **Medium effect**: V = 0.3\n")
    report.append("- **Large effect**: V = 0.5\n\n")

    report.append("## Confidence Intervals\n")
    report.append("- **Level**: 95% (α = 0.05)\n")
    report.append("- **Method for means**: t-distribution\n")
    report.append("- **Method for proportions**: Wilson score interval\n\n")

    report.append("## Limitations\n\n")
    report.append("1. **Sample size**: Small sample sizes for some subgroups may limit statistical power\n")
    report.append("2. **Non-response bias**: 82% response rate; non-respondents may differ systematically\n")
    report.append("3. **Ordinal scales**: Treated as continuous for some calculations (means, correlations)\n")
    report.append("4. **Multiple comparisons**: Multiple statistical tests increase Type I error risk\n")
    report.append("5. **Self-reported data**: Subject to social desirability bias\n\n")

    return report

def main():
    """Main execution function"""
    print("=" * 60)
    print("STATISTICAL TESTS AND VALIDATION")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    df = load_data()
    print(f"Loaded {len(df)} responses")

    # Build comprehensive report
    report_content = []
    report_content.append("# Statistical Tests and Methodology Report\n\n")
    report_content.append(f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    report_content.append("---\n\n")

    # Run tests
    report_content.extend(document_methodology(df))
    report_content.extend(test_winning_teams_differences(df))
    report_content.extend(test_school_differences(df))
    report_content.extend(test_chi_square_associations(df))
    report_content.extend(calculate_confidence_intervals(df))

    # Save report
    with open(OUTPUT_DIR / 'statistical_methodology.md', 'w') as f:
        f.writelines(report_content)

    print("\n" + "=" * 60)
    print("STATISTICAL TESTS AND VALIDATION COMPLETE!")
    print("=" * 60)
    print(f"\nReport saved to: {OUTPUT_DIR / 'statistical_methodology.md'}")

if __name__ == "__main__":
    main()
