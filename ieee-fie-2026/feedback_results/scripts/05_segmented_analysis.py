"""
Segmented Analysis Script for Hackathon Feedback

This script performs comparative analysis across:
1. Schools/colleges
2. Winning teams vs others
3. School types
4. Event awareness channels
"""

import pandas as pd
import numpy as np
from pathlib import Path
from scipy import stats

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

def analyze_by_school(df):
    """Analyze differences by school"""
    print("Analyzing by school...")

    report = []
    report.append("# School-Level Analysis\n\n")

    # Get schools with 5+ responses
    school_counts = df['Name of school/ college'].value_counts()
    major_schools = school_counts[school_counts >= 5].index.tolist()

    report.append(f"**Schools with 5+ responses**: {len(major_schools)}\n\n")

    # Overall satisfaction by school
    report.append("## Overall Satisfaction by School\n\n")
    if 'Overall_encoded' in df.columns:
        school_satisfaction = df.groupby('Name of school/ college')['Overall_encoded'].agg(['mean', 'std', 'count']).sort_values('mean', ascending=False)
        school_satisfaction['mean'] = school_satisfaction['mean'].round(2)
        school_satisfaction['std'] = school_satisfaction['std'].round(2)

        report.append("| School | Mean Score | Std Dev | n |\n")
        report.append("|--------|------------|---------|---|\n")
        for school, row in school_satisfaction.iterrows():
            report.append(f"| {school} | {row['mean']:.2f} | {row['std']:.2f} | {int(row['count'])} |\n")

        report.append(f"\n**Overall mean**: {df['Overall_encoded'].mean():.2f}\n\n")

        # Save table
        school_satisfaction.to_csv(TABLES_DIR / 'satisfaction_by_school.csv')

    # Learning outcomes by school (major schools only)
    report.append("## Learning Outcomes by Major Schools\n\n")
    learning_cols_encoded = [col for col in df.columns if '_encoded' in col and any(x in col for x in ['understanding', 'familiar', 'confident'])]

    if learning_cols_encoded:
        for col in learning_cols_encoded[:3]:  # Top 3 to keep report manageable
            clean_name = col.replace('_encoded', '')
            report.append(f"### {clean_name}\n\n")

            school_learning = df[df['Name of school/ college'].isin(major_schools)].groupby('Name of school/ college')[col].agg(['mean', 'count']).sort_values('mean', ascending=False)
            school_learning['mean'] = school_learning['mean'].round(2)

            report.append("| School | Mean Score | n |\n")
            report.append("|--------|------------|---|\n")
            for school, row in school_learning.iterrows():
                report.append(f"| {school} | {row['mean']:.2f} | {int(row['count'])} |\n")

            report.append(f"\n**Overall mean**: {df[col].mean():.2f}\n\n")

    # Application likelihood by school
    report.append("## Application Likelihood to Leeds CS by School\n\n")
    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'
    if leeds_cs_col in df.columns:
        school_app = df.groupby('Name of school/ college')[leeds_cs_col].agg(['mean', 'count']).sort_values('mean', ascending=False)
        school_app['mean'] = school_app['mean'].round(2)

        report.append("| School | Mean Score | n |\n")
        report.append("|--------|------------|---|\n")
        for school, row in school_app.iterrows():
            report.append(f"| {school} | {row['mean']:.2f} | {int(row['count'])} |\n")

        report.append(f"\n**Overall mean**: {df[leeds_cs_col].mean():.2f}\n\n")

        # Save table
        school_app.to_csv(TABLES_DIR / 'application_likelihood_by_school.csv')

    # Save report
    with open(OUTPUT_DIR / 'school_analysis.md', 'w') as f:
        f.writelines(report)

    print(f"✓ School analysis saved to {OUTPUT_DIR / 'school_analysis.md'}")

def analyze_winning_teams(df):
    """Deep dive into winning teams vs others"""
    print("Analyzing winning teams...")

    report = []
    report.append("# Winning Teams Analysis\n\n")

    winning_teams = ['Cookies', 'Wahid FC', 'I Use Arch BTW']
    df['Team_Category'] = df['Is_Winning_Team'].map({True: 'Winning Teams', False: 'Other Teams'})

    winners_count = df['Is_Winning_Team'].sum()
    others_count = len(df) - winners_count

    report.append(f"- **Winning team responses**: {winners_count}\n")
    report.append(f"- **Other team responses**: {others_count}\n")
    report.append(f"- **Winning teams**: {', '.join(winning_teams)}\n\n")

    # Breakdown by specific winning team
    report.append("## Responses by Winning Team\n\n")
    for team in winning_teams:
        count = len(df[df['Team Name'] == team])
        report.append(f"- **{team}**: {count} responses\n")
    report.append("\n")

    # Overall satisfaction comparison
    report.append("## Satisfaction Comparison\n\n")
    if 'Overall_encoded' in df.columns:
        comparison = df.groupby('Team_Category')['Overall_encoded'].agg(['mean', 'std', 'count'])
        comparison['mean'] = comparison['mean'].round(3)
        comparison['std'] = comparison['std'].round(3)

        report.append("### Overall Satisfaction\n\n")
        report.append("| Team Category | Mean Score | Std Dev | n |\n")
        report.append("|---------------|------------|---------|---|\n")
        for category, row in comparison.iterrows():
            report.append(f"| {category} | {row['mean']:.3f} | {row['std']:.3f} | {int(row['count'])} |\n")

        # Statistical test
        winners_scores = df[df['Is_Winning_Team']]['Overall_encoded'].dropna()
        others_scores = df[~df['Is_Winning_Team']]['Overall_encoded'].dropna()

        if len(winners_scores) > 0 and len(others_scores) > 0:
            u_stat, p_value = stats.mannwhitneyu(winners_scores, others_scores, alternative='two-sided')
            report.append(f"\n**Mann-Whitney U Test**: U={u_stat:.2f}, p={p_value:.4f}")
            if p_value < 0.05:
                report.append(" (Statistically significant difference)")
            else:
                report.append(" (No significant difference)")
            report.append("\n\n")

    # Learning outcomes comparison
    report.append("## Learning Outcomes Comparison\n\n")
    learning_cols_encoded = [col for col in df.columns if '_encoded' in col and any(x in col for x in ['understanding', 'familiar', 'confident'])]

    if learning_cols_encoded:
        comparison_data = []
        for col in learning_cols_encoded:
            clean_name = col.replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')[:50]

            winners_mean = df[df['Is_Winning_Team']][col].mean()
            others_mean = df[~df['Is_Winning_Team']][col].mean()
            diff = winners_mean - others_mean

            # Statistical test
            winners_scores = df[df['Is_Winning_Team']][col].dropna()
            others_scores = df[~df['Is_Winning_Team']][col].dropna()

            if len(winners_scores) > 0 and len(others_scores) > 0:
                u_stat, p_value = stats.mannwhitneyu(winners_scores, others_scores, alternative='two-sided')
            else:
                p_value = np.nan

            comparison_data.append({
                'Outcome': clean_name,
                'Winners_Mean': winners_mean,
                'Others_Mean': others_mean,
                'Difference': diff,
                'p_value': p_value
            })

        comp_df = pd.DataFrame(comparison_data)
        comp_df = comp_df.sort_values('Difference', ascending=False)

        report.append("| Learning Outcome | Winners | Others | Diff | p-value |\n")
        report.append("|------------------|---------|--------|------|----------|\n")
        for _, row in comp_df.iterrows():
            sig = "*" if row['p_value'] < 0.05 else ""
            report.append(f"| {row['Outcome']} | {row['Winners_Mean']:.2f} | {row['Others_Mean']:.2f} | {row['Difference']:+.2f} | {row['p_value']:.3f}{sig} |\n")

        report.append("\n*p < 0.05 indicates statistical significance*\n\n")

        # Save table
        comp_df.to_csv(TABLES_DIR / 'winning_teams_learning_outcomes.csv', index=False)

    # Application likelihood comparison
    report.append("## Application Likelihood Comparison\n\n")
    likelihood_cols_encoded = [col for col in df.columns if '_encoded' in col and 'apply' in col]

    if likelihood_cols_encoded:
        comparison_data = []
        for col in likelihood_cols_encoded:
            clean_name = col.replace('_encoded', '').replace('apply for a ', '').replace('apply for ', '')[:50]

            winners_mean = df[df['Is_Winning_Team']][col].mean()
            others_mean = df[~df['Is_Winning_Team']][col].mean()
            diff = winners_mean - others_mean

            comparison_data.append({
                'Application Type': clean_name,
                'Winners_Mean': winners_mean,
                'Others_Mean': others_mean,
                'Difference': diff
            })

        comp_df = pd.DataFrame(comparison_data)

        report.append("| Application Type | Winners | Others | Diff |\n")
        report.append("|------------------|---------|--------|------|\n")
        for _, row in comp_df.iterrows():
            report.append(f"| {row['Application Type']} | {row['Winners_Mean']:.2f} | {row['Others_Mean']:.2f} | {row['Difference']:+.2f} |\n")

        report.append("\n")

        # Save table
        comp_df.to_csv(TABLES_DIR / 'winning_teams_application_likelihood.csv', index=False)

    # Save report
    with open(OUTPUT_DIR / 'winning_teams_analysis.md', 'w') as f:
        f.writelines(report)

    print(f"✓ Winning teams analysis saved to {OUTPUT_DIR / 'winning_teams_analysis.md'}")

def analyze_by_recruitment_channel(df):
    """Analyze effectiveness of different recruitment channels"""
    print("Analyzing recruitment channels...")

    report = []
    report.append("# Recruitment Channel Analysis\n\n")

    channel_col = 'Where did you hear about the event?'
    if channel_col not in df.columns:
        return

    channel_counts = df[channel_col].value_counts()
    report.append("## Response Distribution by Channel\n\n")
    report.append("| Channel | Responses | Percentage |\n")
    report.append("|---------|-----------|------------|\n")
    for channel, count in channel_counts.items():
        pct = (count / len(df)) * 100
        report.append(f"| {channel} | {count} | {pct:.1f}% |\n")
    report.append("\n")

    # Satisfaction by channel
    report.append("## Satisfaction by Recruitment Channel\n\n")
    if 'Overall_encoded' in df.columns:
        channel_satisfaction = df.groupby(channel_col)['Overall_encoded'].agg(['mean', 'count']).sort_values('mean', ascending=False)
        channel_satisfaction['mean'] = channel_satisfaction['mean'].round(2)

        report.append("| Channel | Mean Satisfaction | n |\n")
        report.append("|---------|-------------------|---|\n")
        for channel, row in channel_satisfaction.iterrows():
            report.append(f"| {channel} | {row['mean']:.2f} | {int(row['count'])} |\n")
        report.append("\n")

    # Application likelihood by channel
    report.append("## Application Likelihood to Leeds CS by Channel\n\n")
    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'
    if leeds_cs_col in df.columns:
        channel_app = df.groupby(channel_col)[leeds_cs_col].agg(['mean', 'count']).sort_values('mean', ascending=False)
        channel_app['mean'] = channel_app['mean'].round(2)

        report.append("| Channel | Mean Likelihood | n |\n")
        report.append("|---------|-----------------|---|\n")
        for channel, row in channel_app.iterrows():
            report.append(f"| {channel} | {row['mean']:.2f} | {int(row['count'])} |\n")
        report.append("\n")

    # Save report
    with open(OUTPUT_DIR / 'recruitment_channel_analysis.md', 'w') as f:
        f.writelines(report)

    print(f"✓ Recruitment channel analysis saved to {OUTPUT_DIR / 'recruitment_channel_analysis.md'}")

def analyze_by_school_type(df):
    """Analyze by school type (specialist, grammar, sixth form college, etc.)"""
    print("Analyzing by school type...")

    report = []
    report.append("# School Type Analysis\n\n")

    # Categorize schools
    def categorize_school(school):
        if pd.isna(school):
            return 'Unknown'
        school = str(school).lower()
        if 'mathematics' in school or 'maths' in school or 'lmas' in school:
            return 'Specialist Maths School'
        elif 'sixth form college' in school or 'notre dame' in school:
            return 'Sixth Form College'
        elif 'grammar' in school:
            return 'Grammar School'
        elif 'high school' in school or 'academy' in school:
            return 'High School/Academy'
        else:
            return 'Other'

    df['School_Type'] = df['Name of school/ college'].apply(categorize_school)

    type_counts = df['School_Type'].value_counts()
    report.append("## Response Distribution by School Type\n\n")
    report.append("| School Type | Responses | Percentage |\n")
    report.append("|-------------|-----------|------------|\n")
    for school_type, count in type_counts.items():
        pct = (count / len(df)) * 100
        report.append(f"| {school_type} | {count} | {pct:.1f}% |\n")
    report.append("\n")

    # Satisfaction by school type
    report.append("## Overall Satisfaction by School Type\n\n")
    if 'Overall_encoded' in df.columns:
        type_satisfaction = df.groupby('School_Type')['Overall_encoded'].agg(['mean', 'std', 'count']).sort_values('mean', ascending=False)
        type_satisfaction['mean'] = type_satisfaction['mean'].round(2)
        type_satisfaction['std'] = type_satisfaction['std'].round(2)

        report.append("| School Type | Mean Score | Std Dev | n |\n")
        report.append("|-------------|------------|---------|---|\n")
        for school_type, row in type_satisfaction.iterrows():
            report.append(f"| {school_type} | {row['mean']:.2f} | {row['std']:.2f} | {int(row['count'])} |\n")
        report.append("\n")

    # Application likelihood by school type
    report.append("## Application Likelihood to Leeds CS by School Type\n\n")
    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds_encoded'
    if leeds_cs_col in df.columns:
        type_app = df.groupby('School_Type')[leeds_cs_col].agg(['mean', 'count']).sort_values('mean', ascending=False)
        type_app['mean'] = type_app['mean'].round(2)

        report.append("| School Type | Mean Likelihood | n |\n")
        report.append("|-------------|-----------------|---|\n")
        for school_type, row in type_app.iterrows():
            report.append(f"| {school_type} | {row['mean']:.2f} | {int(row['count'])} |\n")
        report.append("\n")

    # Save report
    with open(OUTPUT_DIR / 'school_type_analysis.md', 'w') as f:
        f.writelines(report)

    print(f"✓ School type analysis saved to {OUTPUT_DIR / 'school_type_analysis.md'}")

def main():
    """Main execution function"""
    print("=" * 60)
    print("SEGMENTED ANALYSIS")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    df = load_data()
    print(f"Loaded {len(df)} responses")

    # Perform analyses
    analyze_by_school(df)
    analyze_winning_teams(df)
    analyze_by_recruitment_channel(df)
    analyze_by_school_type(df)

    print("\n" + "=" * 60)
    print("SEGMENTED ANALYSIS COMPLETE!")
    print("=" * 60)
    print(f"\nReports saved to: {OUTPUT_DIR}/")

if __name__ == "__main__":
    main()
