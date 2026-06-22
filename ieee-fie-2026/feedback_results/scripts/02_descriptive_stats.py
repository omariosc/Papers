"""
Descriptive Statistics Script for Hackathon Feedback Analysis

This script generates comprehensive descriptive statistics including:
- Response rate analysis
- Demographic breakdowns
- Session ratings distributions
- Learning outcomes analysis
- Application likelihood analysis
"""

import pandas as pd
import numpy as np
from pathlib import Path

# Configuration
INPUT_FILE = Path("feedback_results/data/cleaned_feedback.csv")
OUTPUT_DIR = Path("feedback_results/reports")
TABLES_DIR = Path("feedback_results/tables")
OUTPUT_REPORT = OUTPUT_DIR / "descriptive_statistics.md"

# Ordinal encodings for statistical calculations
SATISFACTION_SCALE = {'Fully': 3, 'Partly': 2, 'Not really': 1}
AGREEMENT_SCALE = {'Strongly agree': 4, 'Agree': 3, 'Disagree': 2, 'Strongly disagree': 1}
LIKELIHOOD_SCALE = {'Very likely': 4, 'Quite Likely': 3, 'Not very likely': 2, 'Very unlikely': 1}

def load_data():
    """Load cleaned data"""
    return pd.read_csv(INPUT_FILE)

def analyze_response_rates(df):
    """Analyze response rates"""
    report = []
    report.append("## Response Rate Analysis\n\n")

    total_students = 94
    responses = len(df)
    response_rate = (responses / total_students) * 100

    report.append(f"- **Total students at event**: {total_students}\n")
    report.append(f"- **Survey responses**: {responses}\n")
    report.append(f"- **Response rate**: {response_rate:.1f}%\n\n")

    # Response rate by school
    report.append("### Response Distribution by School\n\n")
    school_counts = df['Name of school/ college'].value_counts()
    school_pct = (school_counts / len(df) * 100).round(1)

    school_table = pd.DataFrame({
        'School': school_counts.index,
        'Responses': school_counts.values,
        'Percentage': school_pct.values
    })
    school_table.to_csv(TABLES_DIR / 'responses_by_school.csv', index=False)

    report.append("| School | Responses | % of Total |\n")
    report.append("|--------|-----------|------------|\n")
    for _, row in school_table.iterrows():
        report.append(f"| {row['School']} | {row['Responses']} | {row['Percentage']:.1f}% |\n")

    # Response rate by team
    report.append("\n### Response Distribution by Team\n\n")
    team_counts = df['Team Name'].value_counts().head(15)
    team_pct = (team_counts / len(df) * 100).round(1)

    team_table = pd.DataFrame({
        'Team': team_counts.index,
        'Responses': team_counts.values,
        'Percentage': team_pct.values
    })
    team_table.to_csv(TABLES_DIR / 'responses_by_team.csv', index=False)

    report.append("**Top 15 Teams by Response Count:**\n\n")
    report.append("| Team | Responses | % of Total |\n")
    report.append("|------|-----------|------------|\n")
    for _, row in team_table.iterrows():
        winning = " 🏆" if row['Team'] in ['Cookies', 'Wahid FC', 'I Use Arch BTW'] else ""
        report.append(f"| {row['Team']}{winning} | {row['Responses']} | {row['Percentage']:.1f}% |\n")

    # Survey completion time
    report.append("\n### Survey Completion Time\n\n")
    completion_stats = df['Completion_Duration_Minutes'].describe()
    report.append(f"- **Mean**: {completion_stats['mean']:.2f} minutes\n")
    report.append(f"- **Median**: {completion_stats['50%']:.2f} minutes\n")
    report.append(f"- **Min**: {completion_stats['min']:.2f} minutes\n")
    report.append(f"- **Max**: {completion_stats['max']:.2f} minutes\n")
    report.append(f"- **Std Dev**: {completion_stats['std']:.2f} minutes\n\n")

    return report

def analyze_demographics(df):
    """Analyze demographic data"""
    report = []
    report.append("## Demographic Analysis\n\n")

    # Event awareness channels
    report.append("### Where Students Heard About the Event\n\n")
    awareness = df['Where did you hear about the event?'].value_counts()
    awareness_pct = (awareness / len(df) * 100).round(1)

    awareness_table = pd.DataFrame({
        'Channel': awareness.index,
        'Count': awareness.values,
        'Percentage': awareness_pct.values
    })
    awareness_table.to_csv(TABLES_DIR / 'event_awareness_channels.csv', index=False)

    report.append("| Channel | Count | Percentage |\n")
    report.append("|---------|-------|------------|\n")
    for _, row in awareness_table.iterrows():
        report.append(f"| {row['Channel']} | {row['Count']} | {row['Percentage']:.1f}% |\n")

    report.append("\n")
    return report

def analyze_session_ratings(df):
    """Analyze session ratings (Fully/Partly/Not really)"""
    report = []
    report.append("## Session Ratings Analysis\n\n")
    report.append("*Scale: Fully / Partly / Not really*\n\n")

    session_columns = [
        'Overall',
        'Group work/ practical activity',
        'Presenting/ sharing work',
        'Campus Tour',
        'Ambassador Q&A'
    ]

    all_session_data = []

    for col in session_columns:
        if col not in df.columns:
            continue

        report.append(f"### {col}\n\n")

        # Frequency counts
        counts = df[col].value_counts()
        total = counts.sum()
        percentages = (counts / total * 100).round(1)

        # Calculate mean score
        df[f'{col}_encoded'] = df[col].map(SATISFACTION_SCALE)
        mean_score = df[f'{col}_encoded'].mean()
        max_score = 3.0

        # Store for table
        for level in ['Fully', 'Partly', 'Not really']:
            count = counts.get(level, 0)
            pct = percentages.get(level, 0.0)
            all_session_data.append({
                'Session': col,
                'Rating': level,
                'Count': count,
                'Percentage': pct
            })

        report.append("| Rating | Count | Percentage |\n")
        report.append("|--------|-------|------------|\n")
        for level in ['Fully', 'Partly', 'Not really']:
            count = counts.get(level, 0)
            pct = percentages.get(level, 0.0)
            report.append(f"| {level} | {count} | {pct:.1f}% |\n")

        report.append(f"\n**Mean Score**: {mean_score:.2f} / {max_score:.1f}\n")
        report.append(f"**Net Satisfaction** (Fully): {percentages.get('Fully', 0):.1f}%\n\n")

    # Save comprehensive table
    session_table = pd.DataFrame(all_session_data)
    session_table.to_csv(TABLES_DIR / 'session_ratings_detailed.csv', index=False)

    # Summary table
    report.append("### Session Ratings Summary\n\n")
    report.append("| Session | Fully % | Partly % | Not really % | Mean Score |\n")
    report.append("|---------|---------|----------|--------------|------------|\n")
    for col in session_columns:
        if col not in df.columns:
            continue
        counts = df[col].value_counts()
        total = counts.sum()
        fully_pct = (counts.get('Fully', 0) / total * 100)
        partly_pct = (counts.get('Partly', 0) / total * 100)
        not_really_pct = (counts.get('Not really', 0) / total * 100)
        mean_score = df[f'{col}_encoded'].mean()
        report.append(f"| {col} | {fully_pct:.1f}% | {partly_pct:.1f}% | {not_really_pct:.1f}% | {mean_score:.2f} |\n")

    report.append("\n")
    return report

def analyze_learning_outcomes(df):
    """Analyze learning outcomes (agreement scale)"""
    report = []
    report.append("## Learning Outcomes Analysis\n\n")
    report.append("*Scale: Strongly agree / Agree / Disagree / Strongly disagree*\n\n")

    learning_columns = [
        'I have a better understanding of computer science courses at Leeds',
        'I am more familiar with a hackathon event',
        'I feel more confident using Canva/ Figma/ Powerpoint/ GenAI Tools',
        'I am more familiar with The University of Leeds campus',
        'I have a better understanding of AI',
        'I feel more confident working creatively'
    ]

    all_learning_data = []

    for col in learning_columns:
        if col not in df.columns:
            continue

        report.append(f"### {col}\n\n")

        # Frequency counts
        counts = df[col].value_counts()
        total = counts.sum()
        percentages = (counts / total * 100).round(1)

        # Calculate mean score and net agreement
        df[f'{col}_encoded'] = df[col].map(AGREEMENT_SCALE)
        mean_score = df[f'{col}_encoded'].mean()
        max_score = 4.0

        net_agreement = percentages.get('Strongly agree', 0) + percentages.get('Agree', 0)

        # Store for table
        for level in ['Strongly agree', 'Agree', 'Disagree', 'Strongly disagree']:
            count = counts.get(level, 0)
            pct = percentages.get(level, 0.0)
            all_learning_data.append({
                'Statement': col,
                'Response': level,
                'Count': count,
                'Percentage': pct
            })

        report.append("| Response | Count | Percentage |\n")
        report.append("|----------|-------|------------|\n")
        for level in ['Strongly agree', 'Agree', 'Disagree', 'Strongly disagree']:
            count = counts.get(level, 0)
            pct = percentages.get(level, 0.0)
            report.append(f"| {level} | {count} | {pct:.1f}% |\n")

        report.append(f"\n**Mean Score**: {mean_score:.2f} / {max_score:.1f}\n")
        report.append(f"**Net Agreement** (Agree + Strongly Agree): {net_agreement:.1f}%\n\n")

    # Save comprehensive table
    learning_table = pd.DataFrame(all_learning_data)
    learning_table.to_csv(TABLES_DIR / 'learning_outcomes_detailed.csv', index=False)

    # Summary table
    report.append("### Learning Outcomes Summary\n\n")
    report.append("| Statement | Net Agreement % | Mean Score |\n")
    report.append("|-----------|-----------------|------------|\n")
    for col in learning_columns:
        if col not in df.columns:
            continue
        counts = df[col].value_counts()
        total = counts.sum()
        percentages = (counts / total * 100)
        net_agreement = percentages.get('Strongly agree', 0) + percentages.get('Agree', 0)
        mean_score = df[f'{col}_encoded'].mean()

        # Shorten statement for table
        short_name = col.replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')
        report.append(f"| {short_name} | {net_agreement:.1f}% | {mean_score:.2f} |\n")

    report.append("\n")
    return report

def analyze_application_likelihood(df):
    """Analyze application likelihood"""
    report = []
    report.append("## Application Likelihood Analysis\n\n")
    report.append("*Scale: Very likely / Quite Likely / Not very likely / Very unlikely*\n\n")

    likelihood_columns = [
        'apply for a Computer Science degree',
        'apply for a STEM degree using Maths & Physics',
        'apply for a Computer Science degree at the University of Leeds',
        'apply for a STEM degree at the University of Leeds',
        'apply for a Degree Apprenticeship/ alternative option to university'
    ]

    all_likelihood_data = []

    for col in likelihood_columns:
        if col not in df.columns:
            continue

        report.append(f"### {col.capitalize()}\n\n")

        # Frequency counts
        counts = df[col].value_counts()
        total = counts.sum()
        percentages = (counts / total * 100).round(1)

        # Calculate mean score and net likelihood
        df[f'{col}_encoded'] = df[col].map(LIKELIHOOD_SCALE)
        mean_score = df[f'{col}_encoded'].mean()
        max_score = 4.0

        net_likelihood = percentages.get('Very likely', 0) + percentages.get('Quite Likely', 0)

        # Store for table
        for level in ['Very likely', 'Quite Likely', 'Not very likely', 'Very unlikely']:
            count = counts.get(level, 0)
            pct = percentages.get(level, 0.0)
            all_likelihood_data.append({
                'Application Type': col,
                'Response': level,
                'Count': count,
                'Percentage': pct
            })

        report.append("| Response | Count | Percentage |\n")
        report.append("|----------|-------|------------|\n")
        for level in ['Very likely', 'Quite Likely', 'Not very likely', 'Very unlikely']:
            count = counts.get(level, 0)
            pct = percentages.get(level, 0.0)
            report.append(f"| {level} | {count} | {pct:.1f}% |\n")

        report.append(f"\n**Mean Score**: {mean_score:.2f} / {max_score:.1f}\n")
        report.append(f"**Net Likelihood** (Very + Quite Likely): {net_likelihood:.1f}%\n\n")

    # Save comprehensive table
    likelihood_table = pd.DataFrame(all_likelihood_data)
    likelihood_table.to_csv(TABLES_DIR / 'application_likelihood_detailed.csv', index=False)

    # Summary comparison
    report.append("### Application Likelihood Summary\n\n")
    report.append("| Application Type | Net Likelihood % | Mean Score |\n")
    report.append("|------------------|------------------|------------|\n")
    for col in likelihood_columns:
        if col not in df.columns:
            continue
        counts = df[col].value_counts()
        total = counts.sum()
        percentages = (counts / total * 100)
        net_likelihood = percentages.get('Very likely', 0) + percentages.get('Quite Likely', 0)
        mean_score = df[f'{col}_encoded'].mean()

        short_name = col.replace('apply for a ', '').replace('apply for ', '')
        report.append(f"| {short_name} | {net_likelihood:.1f}% | {mean_score:.2f} |\n")

    # Leeds-specific analysis
    report.append("\n### Leeds University Application Interest\n\n")
    if 'apply for a Computer Science degree at the University of Leeds' in df.columns:
        leeds_cs = df['apply for a Computer Science degree at the University of Leeds'].value_counts()
        leeds_total = leeds_cs.sum()
        leeds_pct = (leeds_cs / leeds_total * 100).round(1)
        leeds_likely = leeds_pct.get('Very likely', 0) + leeds_pct.get('Quite Likely', 0)

        report.append(f"- **Students likely to apply to Leeds CS**: {leeds_likely:.1f}%\n")
        report.append(f"  - Very likely: {leeds_pct.get('Very likely', 0):.1f}%\n")
        report.append(f"  - Quite Likely: {leeds_pct.get('Quite Likely', 0):.1f}%\n\n")

    # Reasons for not applying
    report.append("### Reasons for Not Applying to University of Leeds\n\n")
    reasons = df['Reason for not applying to the University of Leeds.'].dropna()
    report.append(f"- **Responses provided**: {len(reasons)} out of {len(df)} ({len(reasons)/len(df)*100:.1f}%)\n")
    report.append(f"- **No response/Not applicable**: {len(df) - len(reasons)} ({(len(df)-len(reasons))/len(df)*100:.1f}%)\n\n")

    if len(reasons) > 0:
        report.append("**Sample reasons** (first 5):\n")
        for idx, reason in enumerate(reasons.head(5), 1):
            report.append(f"{idx}. \"{reason}\"\n")

    report.append("\n")
    return report

def main():
    """Main execution function"""
    print("=" * 60)
    print("DESCRIPTIVE STATISTICS ANALYSIS")
    print("=" * 60)

    # Load data
    print("\nLoading cleaned data...")
    df = load_data()
    print(f"Loaded {len(df)} responses")

    # Build report
    report_content = []
    report_content.append("# Descriptive Statistics Report\n\n")
    report_content.append(f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
    report_content.append(f"**Data**: {len(df)} responses from Hack for Humanity Hackathon\n\n")
    report_content.append("---\n\n")

    # Generate each section
    print("\nAnalyzing response rates...")
    report_content.extend(analyze_response_rates(df))

    print("Analyzing demographics...")
    report_content.extend(analyze_demographics(df))

    print("Analyzing session ratings...")
    report_content.extend(analyze_session_ratings(df))

    print("Analyzing learning outcomes...")
    report_content.extend(analyze_learning_outcomes(df))

    print("Analyzing application likelihood...")
    report_content.extend(analyze_application_likelihood(df))

    # Save report
    print(f"\nSaving report to {OUTPUT_REPORT}...")
    with open(OUTPUT_REPORT, 'w') as f:
        f.writelines(report_content)

    print("\n" + "=" * 60)
    print("DESCRIPTIVE STATISTICS COMPLETE!")
    print("=" * 60)
    print(f"\nReport saved to: {OUTPUT_REPORT}")
    print(f"Tables saved to: {TABLES_DIR}/")

if __name__ == "__main__":
    main()
