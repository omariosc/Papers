"""
Data Cleaning Script for Hackathon Feedback Analysis

This script:
1. Loads the raw feedback data from xlsx
2. Normalizes team names and school names
3. Handles missing values
4. Creates cleaned dataset for subsequent analysis
5. Generates a data quality report and data dictionary
"""

import pandas as pd
import numpy as np
from pathlib import Path

# Configuration
INPUT_FILE = "Hack for Humanity - Student Feedback(1-77).xlsx"
OUTPUT_DIR = Path("feedback_results/data")
CLEANED_FILE = OUTPUT_DIR / "cleaned_feedback.csv"
DATA_DICT_FILE = OUTPUT_DIR / "data_dictionary.md"
QUALITY_REPORT_FILE = OUTPUT_DIR / "data_quality_report.md"

def normalize_team_name(name):
    """Normalize team names by handling case variations and spelling"""
    if pd.isna(name):
        return name

    name = str(name).strip()
    name_lower = name.lower()

    # Normalize winning teams
    if 'cookies' in name_lower:
        return 'Cookies'
    if 'wahid' in name_lower and 'f' in name_lower and 'c' in name_lower and 'speed' not in name_lower:
        return 'Wahid FC'
    if 'wahid for speed' in name_lower:
        return 'Wahid for Speed'
    if 'i use arch btw' in name_lower:
        return 'I Use Arch BTW'

    # Normalize other teams
    if 'l3th4l' in name_lower:
        return 'L3TH4L 5'
    if 'lmasolver' in name_lower and 'lmasolvers' not in name_lower:
        return 'LMaSolver'
    if 'lmasolvers' in name_lower:
        return 'LMaSolvers'
    if 'lmasigma' in name_lower:
        return 'LMaSigmas'
    if 'green' in name_lower and 'horse' in name_lower:
        return 'Green Horse'
    if 'stephen wood' in name_lower or 'steven wood' in name_lower:
        return 'Stephen Wood FC'
    if 'quantum gamerz' in name_lower:
        return 'Quantum Gamerz'
    if 'dream team' in name_lower:
        return 'Dream Team'
    if 'f-d-e squad' in name_lower:
        return 'F-D-E Squad'
    if 'round robin' in name_lower:
        return 'Round Robin'
    if 'binary bandits' in name_lower:
        return 'Binary Bandits'
    if "bob's team" in name_lower:
        return "Bob's Team"
    if 'magic worms' in name_lower:
        return 'Magic Worms'
    if 'milanos' in name_lower:
        return 'Milanos'
    if 'notre allerton' in name_lower or 'notre/allerton' in name_lower:
        return 'Notre Allerton'
    if 'the incredibles' in name_lower:
        return 'The Incredibles'
    if "ty's team" in name_lower:
        return "Ty's Team"

    # Return original if no match (capitalized)
    return name

def normalize_school_name(name):
    """Normalize school/college names"""
    if pd.isna(name):
        return name

    name = str(name).strip()
    name_lower = name.lower()

    # Leeds Mathematics School variants
    if 'leeds' in name_lower and ('math' in name_lower or 'lmas' in name_lower):
        return 'Leeds Mathematics School'

    # Greenhead College
    if 'greenhead' in name_lower:
        return 'Greenhead College'

    # Notre Dame
    if 'notre dame' in name_lower:
        return 'Notre Dame Catholic Sixth Form College'

    # Allerton variants
    if 'allerton grange' in name_lower or 'allertongrange' in name_lower:
        return 'Allerton Grange Sixth Form'
    if 'allerton high' in name_lower:
        return 'Allerton High School'

    # Abbey Grange
    if 'abbey grange' in name_lower:
        return 'Abbey Grange CofE Academy'

    # Wyke
    if 'wyke' in name_lower:
        return 'Wyke Sixth Form College'

    # Horsforth
    if 'horsforth' in name_lower:
        return 'Horsforth School'

    # Lawnswood
    if 'lawnswood' in name_lower:
        return 'Lawnswood School'

    # Pudsey
    if 'pudsey' in name_lower:
        return 'Pudsey Grammar School'

    # Ripley St. Thomas
    if 'ripley' in name_lower:
        return 'Ripley St. Thomas Sixth Form'

    # Return original if no match
    return name

def load_and_clean_data():
    """Load and clean the feedback data"""
    print("Loading data...")
    df = pd.read_excel(INPUT_FILE)

    print(f"Loaded {len(df)} responses with {len(df.columns)} columns")

    # Store original counts
    original_team_count = df['Team Name'].nunique()
    original_school_count = df['Name of school/ college'].nunique()

    # Normalize team names
    print("\nNormalizing team names...")
    df['Team Name'] = df['Team Name'].apply(normalize_team_name)

    # Normalize school names
    print("Normalizing school names...")
    df['Name of school/ college'] = df['Name of school/ college'].apply(normalize_school_name)

    # Create winning team flag
    winning_teams = ['Cookies', 'Wahid FC', 'I Use Arch BTW']
    df['Is_Winning_Team'] = df['Team Name'].isin(winning_teams)

    # Clean up column names (strip whitespace)
    df.columns = df.columns.str.strip()

    # Calculate completion time
    df['Start time'] = pd.to_datetime(df['Start time'])
    df['Completion time'] = pd.to_datetime(df['Completion time'])
    df['Completion_Duration_Minutes'] = (df['Completion time'] - df['Start time']).dt.total_seconds() / 60

    new_team_count = df['Team Name'].nunique()
    new_school_count = df['Name of school/ college'].nunique()

    print(f"\nTeam names normalized: {original_team_count} -> {new_team_count} unique teams")
    print(f"School names normalized: {original_school_count} -> {new_school_count} unique schools")
    print(f"Winning team responses: {df['Is_Winning_Team'].sum()}")

    return df

def generate_data_quality_report(df):
    """Generate a data quality report"""
    print("\nGenerating data quality report...")

    report = []
    report.append("# Data Quality Report\n")
    report.append(f"**Generated:** {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

    report.append("## Overall Statistics\n")
    report.append(f"- Total responses: {len(df)}\n")
    report.append(f"- Total columns: {len(df.columns)}\n")
    report.append(f"- Response rate: 77/94 = 82.0%\n\n")

    report.append("## Missing Values Analysis\n")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    missing_df = pd.DataFrame({
        'Column': missing.index,
        'Missing Count': missing.values,
        'Missing %': missing_pct.values
    })
    missing_df = missing_df[missing_df['Missing Count'] > 0].sort_values('Missing Count', ascending=False)

    if len(missing_df) > 0:
        report.append("| Column | Missing Count | Missing % |\n")
        report.append("|--------|---------------|----------|\n")
        for _, row in missing_df.iterrows():
            report.append(f"| {row['Column']} | {row['Missing Count']} | {row['Missing %']}% |\n")
    else:
        report.append("No missing values detected.\n")

    report.append("\n## Team Names (After Normalization)\n")
    team_counts = df['Team Name'].value_counts()
    report.append(f"- Unique teams: {len(team_counts)}\n")
    report.append(f"- Winning teams identified: {df['Is_Winning_Team'].sum()} responses\n\n")
    report.append("Top 10 teams by response count:\n")
    for team, count in team_counts.head(10).items():
        winning_flag = " [WINNER]" if team in ['Cookies', 'Wahid FC', 'I Use Arch BTW'] else ""
        report.append(f"- {team}: {count}{winning_flag}\n")

    report.append("\n## School Distribution (After Normalization)\n")
    school_counts = df['Name of school/ college'].value_counts()
    report.append(f"- Unique schools: {len(school_counts)}\n\n")
    report.append("All schools by response count:\n")
    for school, count in school_counts.items():
        report.append(f"- {school}: {count}\n")

    report.append("\n## Completion Time Statistics\n")
    report.append(f"- Mean: {df['Completion_Duration_Minutes'].mean():.2f} minutes\n")
    report.append(f"- Median: {df['Completion_Duration_Minutes'].median():.2f} minutes\n")
    report.append(f"- Min: {df['Completion_Duration_Minutes'].min():.2f} minutes\n")
    report.append(f"- Max: {df['Completion_Duration_Minutes'].max():.2f} minutes\n")

    # Write report
    with open(QUALITY_REPORT_FILE, 'w') as f:
        f.writelines(report)

    print(f"Data quality report saved to {QUALITY_REPORT_FILE}")

def generate_data_dictionary(df):
    """Generate a data dictionary"""
    print("\nGenerating data dictionary...")

    dict_content = []
    dict_content.append("# Data Dictionary\n\n")
    dict_content.append("## Column Descriptions\n\n")

    # Define column descriptions
    column_descriptions = {
        'ID': 'Unique response identifier',
        'Start time': 'Timestamp when survey was started',
        'Completion time': 'Timestamp when survey was completed',
        'Email': 'Email address (anonymized)',
        'Reason for attending? Please tell us why you wanted to take part in the day.': 'Open-ended response about motivation for attending',
        'Name of school/ college': 'School or college name (normalized)',
        'Team Name': 'Team name (normalized)',
        'Where did you hear about the event?': 'Recruitment channel',
        'Overall': 'Overall satisfaction rating (Fully/Partly/Not really)',
        'Group work/ practical activity': 'Rating for group work session (Fully/Partly/Not really)',
        'Presenting/ sharing work': 'Rating for presentation session (Fully/Partly/Not really)',
        'Campus Tour': 'Rating for campus tour (Fully/Partly/Not really)',
        'Ambassador Q&A': 'Rating for ambassador Q&A session (Fully/Partly/Not really)',
        'What was most enjoyable and what will you take away from the day?': 'Open-ended response about key takeaways',
        'I have a better understanding of computer science courses at Leeds': 'Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree)',
        'I am more familiar with a hackathon event': 'Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree)',
        'I feel more confident using Canva/ Figma/ Powerpoint/ GenAI Tools': 'Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree)',
        'I am more familiar with The University of Leeds campus': 'Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree)',
        'I have a better understanding of AI': 'Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree)',
        'I feel more confident working creatively': 'Agreement scale (Strongly agree/Agree/Disagree/Strongly disagree)',
        'apply for a Computer Science degree': 'Likelihood of applying for CS degree (Very likely/Quite Likely/Not very likely/Very unlikely)',
        'apply for a STEM degree using Maths & Physics': 'Likelihood of applying for STEM degree (Very likely/Quite Likely/Not very likely/Very unlikely)',
        'apply for a Computer Science degree at the University of Leeds': 'Likelihood of applying to Leeds CS (Very likely/Quite Likely/Not very likely/Very unlikely)',
        'apply for a STEM degree at the University of Leeds': 'Likelihood of applying to Leeds STEM (Very likely/Quite Likely/Not very likely/Very unlikely)',
        'apply for a Degree Apprenticeship/ alternative option to university': 'Likelihood of alternative route (Very likely/Quite Likely/Not very likely/Very unlikely)',
        'Reason for not applying to the University of Leeds.': 'Open-ended response about barriers to Leeds application',
        'Are there any improvements that could be made? Any other comments.': 'Open-ended response with suggestions',
        'Is_Winning_Team': 'Boolean flag indicating if team was a winner (Cookies, Wahid FC, or I Use Arch BTW)',
        'Completion_Duration_Minutes': 'Time taken to complete survey in minutes'
    }

    dict_content.append("| Column Name | Description | Data Type |\n")
    dict_content.append("|-------------|-------------|----------|\n")

    for col in df.columns:
        desc = column_descriptions.get(col, 'No description available')
        dtype = str(df[col].dtype)
        dict_content.append(f"| {col} | {desc} | {dtype} |\n")

    dict_content.append("\n## Scale Definitions\n\n")
    dict_content.append("### Session Rating Scale\n")
    dict_content.append("- **Fully**: Fully satisfied/engaged\n")
    dict_content.append("- **Partly**: Partially satisfied/engaged\n")
    dict_content.append("- **Not really**: Not satisfied/engaged\n\n")

    dict_content.append("### Agreement Scale\n")
    dict_content.append("- **Strongly agree**: Complete agreement with statement\n")
    dict_content.append("- **Agree**: General agreement with statement\n")
    dict_content.append("- **Disagree**: General disagreement with statement\n")
    dict_content.append("- **Strongly disagree**: Complete disagreement with statement\n\n")

    dict_content.append("### Likelihood Scale\n")
    dict_content.append("- **Very likely**: High likelihood of action\n")
    dict_content.append("- **Quite Likely**: Moderate likelihood of action\n")
    dict_content.append("- **Not very likely**: Low likelihood of action\n")
    dict_content.append("- **Very unlikely**: Minimal likelihood of action\n\n")

    dict_content.append("## Winning Teams\n")
    dict_content.append("The following teams were identified as winning teams:\n")
    dict_content.append("1. **Cookies**\n")
    dict_content.append("2. **Wahid FC**\n")
    dict_content.append("3. **I Use Arch BTW**\n")

    # Write dictionary
    with open(DATA_DICT_FILE, 'w') as f:
        f.writelines(dict_content)

    print(f"Data dictionary saved to {DATA_DICT_FILE}")

def main():
    """Main execution function"""
    print("=" * 60)
    print("HACKATHON FEEDBACK DATA CLEANING")
    print("=" * 60)

    # Load and clean data
    df = load_and_clean_data()

    # Save cleaned data
    print(f"\nSaving cleaned data to {CLEANED_FILE}...")
    df.to_csv(CLEANED_FILE, index=False)
    print(f"✓ Cleaned data saved ({len(df)} rows, {len(df.columns)} columns)")

    # Generate reports
    generate_data_quality_report(df)
    generate_data_dictionary(df)

    print("\n" + "=" * 60)
    print("DATA CLEANING COMPLETE!")
    print("=" * 60)
    print(f"\nOutputs:")
    print(f"  - {CLEANED_FILE}")
    print(f"  - {DATA_DICT_FILE}")
    print(f"  - {QUALITY_REPORT_FILE}")

if __name__ == "__main__":
    main()
