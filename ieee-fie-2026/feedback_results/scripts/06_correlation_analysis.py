"""
Correlation and Predictive Analysis Script

This script:
1. Examines correlations between satisfaction, learning, and application likelihood
2. Identifies predictive factors for key outcomes
3. Analyzes barriers to Leeds application
"""

import pandas as pd
import numpy as np
from pathlib import Path
from scipy import stats
from scipy.stats import spearmanr
import warnings
warnings.filterwarnings('ignore')

# Configuration
INPUT_FILE = Path("feedback_results/data/cleaned_feedback.csv")
OUTPUT_DIR = Path("feedback_results/reports")
TABLES_DIR = Path("feedback_results/tables")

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

def analyze_satisfaction_to_application(df):
    """Analyze correlation between satisfaction and application likelihood"""
    print("Analyzing satisfaction → application correlations...")

    report = []
    report.append("# Correlation Analysis: Satisfaction → Application Likelihood\n\n")

    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'

    if 'Overall_encoded' not in df.columns or leeds_cs_col not in df.columns:
        report.append("Required columns not found.\n")
        return report

    # Overall satisfaction to Leeds CS application
    data = df[['Overall_encoded', leeds_cs_col]].dropna()
    if len(data) > 0:
        corr, p_value = spearmanr(data['Overall_encoded'], data[leeds_cs_col])

        report.append("## Overall Satisfaction → Leeds CS Application\n\n")
        report.append(f"- **Spearman correlation**: {corr:.3f}\n")
        report.append(f"- **p-value**: {p_value:.4f}\n")
        report.append(f"- **Significance**: {'Yes' if p_value < 0.05 else 'No'} (p < 0.05)\n")
        report.append(f"- **Interpretation**: {'Significant positive relationship' if corr > 0 and p_value < 0.05 else 'No significant relationship'}\n\n")

    # Individual session ratings to Leeds CS application
    report.append("## Individual Session Ratings → Leeds CS Application\n\n")
    session_cols_encoded = [col for col in df.columns if '_encoded' in col and any(s in col for s in ['Overall', 'Group work', 'Presenting', 'Campus', 'Ambassador'])]

    correlation_data = []
    for col in session_cols_encoded:
        clean_name = col.replace('_encoded', '')
        data = df[[col, leeds_cs_col]].dropna()
        if len(data) > 0:
            corr, p_value = spearmanr(data[col], data[leeds_cs_col])
            correlation_data.append({
                'Session': clean_name,
                'Correlation': corr,
                'p_value': p_value,
                'Significant': 'Yes' if p_value < 0.05 else 'No'
            })

    if correlation_data:
        corr_df = pd.DataFrame(correlation_data).sort_values('Correlation', ascending=False)

        report.append("| Session | Correlation | p-value | Significant |\n")
        report.append("|---------|-------------|---------|-------------|\n")
        for _, row in corr_df.iterrows():
            report.append(f"| {row['Session']} | {row['Correlation']:.3f} | {row['p_value']:.4f} | {row['Significant']} |\n")

        report.append("\n")

        # Save table
        corr_df.to_csv(TABLES_DIR / 'correlation_sessions_to_leeds_cs.csv', index=False)

    return report

def analyze_learning_to_application(df):
    """Analyze correlation between learning outcomes and application likelihood"""
    print("Analyzing learning outcomes → application correlations...")

    report = []
    report.append("# Correlation Analysis: Learning Outcomes → Application Likelihood\n\n")

    learning_cols_encoded = [col for col in df.columns if '_encoded' in col and any(x in col for x in ['understanding', 'familiar', 'confident'])]
    app_cols_encoded = [col for col in df.columns if '_encoded' in col and 'apply' in col]

    if not learning_cols_encoded or not app_cols_encoded:
        report.append("Required columns not found.\n")
        return report

    # Focus on Leeds CS application
    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'

    if leeds_cs_col in df.columns:
        report.append("## Learning Outcomes → Leeds CS Application\n\n")

        correlation_data = []
        for col in learning_cols_encoded:
            clean_name = col.replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')
            data = df[[col, leeds_cs_col]].dropna()
            if len(data) > 0:
                corr, p_value = spearmanr(data[col], data[leeds_cs_col])
                correlation_data.append({
                    'Learning Outcome': clean_name,
                    'Correlation': corr,
                    'p_value': p_value,
                    'Significant': 'Yes' if p_value < 0.05 else 'No'
                })

        if correlation_data:
            corr_df = pd.DataFrame(correlation_data).sort_values('Correlation', ascending=False)

            report.append("| Learning Outcome | Correlation | p-value | Significant |\n")
            report.append("|------------------|-------------|---------|-------------|\n")
            for _, row in corr_df.iterrows():
                report.append(f"| {row['Learning Outcome']} | {row['Correlation']:.3f} | {row['p_value']:.4f} | {row['Significant']} |\n")

            report.append("\n**Interpretation**: Positive correlations suggest that students who gained these learning outcomes are more likely to apply to Leeds CS.\n\n")

            # Save table
            corr_df.to_csv(TABLES_DIR / 'correlation_learning_to_leeds_cs.csv', index=False)

    return report

def analyze_session_to_overall(df):
    """Analyze which sessions predict overall satisfaction"""
    print("Analyzing session contributions to overall satisfaction...")

    report = []
    report.append("# Predictive Analysis: Which Sessions Drive Overall Satisfaction?\n\n")

    if 'Overall_encoded' not in df.columns:
        report.append("Overall satisfaction column not found.\n")
        return report

    session_cols_encoded = [col for col in df.columns if '_encoded' in col and any(s in col for s in ['Group work', 'Presenting', 'Campus', 'Ambassador'])]

    if not session_cols_encoded:
        report.append("Session columns not found.\n")
        return report

    correlation_data = []
    for col in session_cols_encoded:
        clean_name = col.replace('_encoded', '')
        data = df[[col, 'Overall_encoded']].dropna()
        if len(data) > 0:
            corr, p_value = spearmanr(data[col], data['Overall_encoded'])
            correlation_data.append({
                'Session': clean_name,
                'Correlation': corr,
                'p_value': p_value,
                'Significant': 'Yes' if p_value < 0.05 else 'No'
            })

    if correlation_data:
        corr_df = pd.DataFrame(correlation_data).sort_values('Correlation', ascending=False)

        report.append("| Session | Correlation with Overall | p-value | Significant |\n")
        report.append("|---------|--------------------------|---------|-------------|\n")
        for _, row in corr_df.iterrows():
            report.append(f"| {row['Session']} | {row['Correlation']:.3f} | {row['p_value']:.4f} | {row['Significant']} |\n")

        report.append("\n**Key Finding**: Sessions with highest correlation are strongest predictors of overall satisfaction.\n\n")

        # Save table
        corr_df.to_csv(TABLES_DIR / 'predictors_of_overall_satisfaction.csv', index=False)

    return report

def analyze_tool_confidence_to_creativity(df):
    """Analyze relationship between tool confidence and creative confidence"""
    print("Analyzing tool confidence → creative confidence...")

    report = []
    report.append("# Correlation Analysis: Tool Confidence → Creative Confidence\n\n")

    tool_col = 'I feel more confident using Canva/ Figma/ Powerpoint/ GenAI Tools_encoded'
    creative_col = 'I feel more confident working creatively_encoded'

    if tool_col in df.columns and creative_col in df.columns:
        data = df[[tool_col, creative_col]].dropna()
        if len(data) > 0:
            corr, p_value = spearmanr(data[tool_col], data[creative_col])

            report.append(f"- **Spearman correlation**: {corr:.3f}\n")
            report.append(f"- **p-value**: {p_value:.4f}\n")
            report.append(f"- **Significance**: {'Yes' if p_value < 0.05 else 'No'}\n")
            report.append(f"- **Sample size**: {len(data)}\n\n")

            if corr > 0.5 and p_value < 0.05:
                report.append("**Interpretation**: Strong positive relationship - students who gain tool confidence also feel more confident working creatively.\n\n")
            elif corr > 0 and p_value < 0.05:
                report.append("**Interpretation**: Moderate positive relationship between tool confidence and creative confidence.\n\n")
            else:
                report.append("**Interpretation**: No significant relationship observed.\n\n")
    else:
        report.append("Required columns not found.\n\n")

    return report

def analyze_ai_understanding_to_cs_interest(df):
    """Analyze relationship between AI understanding and CS degree interest"""
    print("Analyzing AI understanding → CS degree interest...")

    report = []
    report.append("# Correlation Analysis: AI Understanding → CS Degree Interest\n\n")

    ai_col = 'I have a better understanding of AI_encoded'
    cs_degree_col = 'apply for a Computer Science degree_encoded'
    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'

    if ai_col not in df.columns:
        report.append("AI understanding column not found.\n\n")
        return report

    # General CS degree
    if cs_degree_col in df.columns:
        data = df[[ai_col, cs_degree_col]].dropna()
        if len(data) > 0:
            corr, p_value = spearmanr(data[ai_col], data[cs_degree_col])

            report.append("## AI Understanding → General CS Degree Application\n\n")
            report.append(f"- **Correlation**: {corr:.3f}\n")
            report.append(f"- **p-value**: {p_value:.4f}\n")
            report.append(f"- **Significant**: {'Yes' if p_value < 0.05 else 'No'}\n\n")

    # Leeds CS specifically
    if leeds_cs_col in df.columns:
        data = df[[ai_col, leeds_cs_col]].dropna()
        if len(data) > 0:
            corr, p_value = spearmanr(data[ai_col], data[leeds_cs_col])

            report.append("## AI Understanding → Leeds CS Application\n\n")
            report.append(f"- **Correlation**: {corr:.3f}\n")
            report.append(f"- **p-value**: {p_value:.4f}\n")
            report.append(f"- **Significant**: {'Yes' if p_value < 0.05 else 'No'}\n\n")

    return report

def analyze_predictors_of_leeds_cs(df):
    """Comprehensive analysis of all predictors of Leeds CS application"""
    print("Analyzing all predictors of Leeds CS application...")

    report = []
    report.append("# Comprehensive Predictive Factors for Leeds CS Application\n\n")

    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'

    if leeds_cs_col not in df.columns:
        report.append("Leeds CS application column not found.\n")
        return report

    # Get all encoded columns (except Leeds CS itself and other application columns)
    predictor_cols = [col for col in df.columns if '_encoded' in col and 'apply' not in col]

    correlation_data = []
    for col in predictor_cols:
        clean_name = col.replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')[:60]
        data = df[[col, leeds_cs_col]].dropna()
        if len(data) > 0:
            corr, p_value = spearmanr(data[col], data[leeds_cs_col])
            correlation_data.append({
                'Factor': clean_name,
                'Correlation': corr,
                'p_value': p_value,
                'Significant': 'Yes' if p_value < 0.05 else 'No',
                'Abs_Correlation': abs(corr)
            })

    if correlation_data:
        corr_df = pd.DataFrame(correlation_data).sort_values('Abs_Correlation', ascending=False)

        report.append("## All Factors Ranked by Correlation Strength\n\n")
        report.append("| Factor | Correlation | p-value | Significant |\n")
        report.append("|--------|-------------|---------|-------------|\n")
        for _, row in corr_df.iterrows():
            report.append(f"| {row['Factor']} | {row['Correlation']:+.3f} | {row['p_value']:.4f} | {row['Significant']} |\n")

        report.append("\n")

        # Top 5 positive predictors
        top_positive = corr_df[corr_df['Correlation'] > 0].head(5)
        if len(top_positive) > 0:
            report.append("## Top 5 Positive Predictors\n\n")
            for idx, (_, row) in enumerate(top_positive.iterrows(), 1):
                report.append(f"{idx}. **{row['Factor']}** (r = {row['Correlation']:.3f}, p = {row['p_value']:.4f})\n")
            report.append("\n")

        # Save comprehensive table
        corr_df.to_csv(TABLES_DIR / 'all_predictors_leeds_cs.csv', index=False)

    return report

def main():
    """Main execution function"""
    print("=" * 60)
    print("CORRELATION & PREDICTIVE ANALYSIS")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    df = load_data()
    print(f"Loaded {len(df)} responses")

    # Build comprehensive report
    report_content = []
    report_content.append("# Correlation and Predictive Analysis Report\n\n")
    report_content.append(f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    report_content.append("---\n\n")

    # Run analyses
    report_content.extend(analyze_satisfaction_to_application(df))
    report_content.extend(analyze_learning_to_application(df))
    report_content.extend(analyze_session_to_overall(df))
    report_content.extend(analyze_tool_confidence_to_creativity(df))
    report_content.extend(analyze_ai_understanding_to_cs_interest(df))
    report_content.extend(analyze_predictors_of_leeds_cs(df))

    # Save main report
    with open(OUTPUT_DIR / 'correlation_analysis.md', 'w') as f:
        f.writelines(report_content)

    print("\n" + "=" * 60)
    print("CORRELATION & PREDICTIVE ANALYSIS COMPLETE!")
    print("=" * 60)
    print(f"\nReport saved to: {OUTPUT_DIR / 'correlation_analysis.md'}")

if __name__ == "__main__":
    main()
