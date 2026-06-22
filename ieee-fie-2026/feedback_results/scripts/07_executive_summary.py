"""
Executive Summary Generator

This script synthesizes all analysis findings into a comprehensive executive summary
including key metrics, highlights, insights, and recommendations.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json

# Configuration
INPUT_FILE = Path("feedback_results/data/cleaned_feedback.csv")
OUTPUT_DIR = Path("feedback_results")
REPORTS_DIR = Path("feedback_results/reports")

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

def generate_key_metrics(df):
    """Generate key metrics section"""
    report = []
    report.append("## 📊 Key Metrics\n\n")

    # Response rate
    response_rate = (len(df) / 94) * 100
    report.append(f"### Response Rate\n")
    report.append(f"**{len(df)}/94 students responded ({response_rate:.1f}%)**\n\n")

    # Overall satisfaction
    if 'Overall' in df.columns:
        counts = df['Overall'].value_counts()
        total = counts.sum()
        fully = (counts.get('Fully', 0) / total * 100)
        partly = (counts.get('Partly', 0) / total * 100)
        mean_score = df['Overall_encoded'].mean() if 'Overall_encoded' in df.columns else 0

        report.append(f"### Overall Satisfaction\n")
        report.append(f"- **{fully:.1f}%** reported 'Fully' satisfied\n")
        report.append(f"- **{partly:.1f}%** reported 'Partly' satisfied\n")
        report.append(f"- **Mean score**: {mean_score:.2f}/3.0\n\n")

    # Top learning outcomes
    report.append(f"### Top Learning Outcomes (% Agreement)\n")
    learning_cols = [
        'I am more familiar with a hackathon event',
        'I feel more confident working creatively',
        'I feel more confident using Canva/ Figma/ Powerpoint/ GenAI Tools'
    ]

    for col in learning_cols:
        if col in df.columns:
            counts = df[col].value_counts()
            total = counts.sum()
            agreement = (counts.get('Strongly agree', 0) + counts.get('Agree', 0)) / total * 100
            short_name = col.replace('I am more familiar with ', '').replace('I feel more confident ', '').replace('I have a better understanding of ', '')
            report.append(f"- **{short_name}**: {agreement:.1f}%\n")

    report.append("\n")

    # Application to Leeds CS
    leeds_cs_col = 'apply for a Computer Science degree at the University of Leeds'
    if leeds_cs_col in df.columns:
        counts = df[leeds_cs_col].value_counts()
        total = counts.sum()
        likely = (counts.get('Very likely', 0) + counts.get('Quite Likely', 0)) / total * 100

        report.append(f"### Application Interest\n")
        report.append(f"**{likely:.1f}%** of students are likely to apply to Leeds for Computer Science\n\n")

    return report

def generate_highlights(df):
    """Generate highlights section"""
    report = []
    report.append("## ✨ Highlights\n\n")

    # Highest-rated sessions
    report.append("### Highest-Rated Sessions\n")
    session_cols = ['Group work/ practical activity', 'Presenting/ sharing work', 'Overall']
    session_scores = {}

    for col in session_cols:
        if f'{col}_encoded' in df.columns:
            score = df[f'{col}_encoded'].mean()
            session_scores[col] = score

    sorted_sessions = sorted(session_scores.items(), key=lambda x: x[1], reverse=True)

    for idx, (session, score) in enumerate(sorted_sessions[:3], 1):
        pct_fully = (df[session].value_counts().get('Fully', 0) / len(df) * 100) if session in df.columns else 0
        report.append(f"{idx}. **{session}** - Mean: {score:.2f}/3.0 ({pct_fully:.1f}% 'Fully')\n")

    report.append("\n")

    # Strongest learning outcomes
    report.append("### Strongest Learning Outcomes\n")
    learning_cols_encoded = [col for col in df.columns if '_encoded' in col and any(x in col for x in ['understanding', 'familiar', 'confident'])]

    learning_scores = {}
    for col in learning_cols_encoded:
        clean_name = col.replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')
        score = df[col].mean()
        learning_scores[clean_name] = score

    sorted_learning = sorted(learning_scores.items(), key=lambda x: x[1], reverse=True)

    for idx, (outcome, score) in enumerate(sorted_learning[:3], 1):
        report.append(f"{idx}. **{outcome}** - Mean: {score:.2f}/4.0\n")

    report.append("\n")

    # Most common motivations (from qualitative data)
    report.append("### Most Common Motivations for Attending\n")
    motivations_col = 'Reason for attending? Please tell us why you wanted to take part in the day.'
    if motivations_col in df.columns:
        all_text = ' '.join(df[motivations_col].dropna().astype(str).str.lower())
        keywords = {
            'CV/Personal Statement': all_text.count('cv') + all_text.count('personal statement'),
            'Experience/Skills': all_text.count('experience') + all_text.count('skills'),
            'Interest in CS': all_text.count('computer science') + all_text.count('computing'),
            'Team/Social': all_text.count('team') + all_text.count('group'),
            'University Exploration': all_text.count('university') + all_text.count('uni')
        }

        sorted_motivations = sorted(keywords.items(), key=lambda x: x[1], reverse=True)
        for idx, (motivation, count) in enumerate(sorted_motivations[:5], 1):
            if count > 0:
                report.append(f"{idx}. {motivation} ({count} mentions)\n")

    report.append("\n")

    return report

def generate_improvements(df):
    """Generate areas for improvement"""
    report = []
    report.append("## 🔧 Areas for Improvement\n\n")

    # Lower-rated sessions
    report.append("### Sessions with Room for Improvement\n")
    session_cols_encoded = [col for col in df.columns if '_encoded' in col and any(s in col for s in ['Campus', 'Ambassador'])]

    session_scores = {}
    for col in session_cols_encoded:
        clean_name = col.replace('_encoded', '')
        score = df[col].mean()
        session_scores[clean_name] = score

    sorted_sessions = sorted(session_scores.items(), key=lambda x: x[1])

    for session, score in sorted_sessions:
        pct_fully = (df[session].value_counts().get('Fully', 0) / len(df) * 100) if session in df.columns else 0
        report.append(f"- **{session}**: {pct_fully:.1f}% 'Fully' satisfied (mean: {score:.2f}/3.0)\n")

    report.append("\n")

    # Common suggestions
    report.append("### Common Suggestions from Students\n")
    improvements_col = 'Are there any improvements that could be made? Any other comments.'
    if improvements_col in df.columns:
        responses = df[improvements_col].dropna().tolist()
        if len(responses) > 0:
            all_text = ' '.join([str(r).lower() for r in responses])

            # Look for common themes
            common_themes = {
                'More time needed': all_text.count('time') + all_text.count('longer') + all_text.count('rushed'),
                'Food/catering': all_text.count('food') + all_text.count('lunch') + all_text.count('snacks'),
                'More information/clarity': all_text.count('more information') + all_text.count('clearer'),
                'Different activity/variety': all_text.count('different') + all_text.count('variety')
            }

            sorted_themes = sorted(common_themes.items(), key=lambda x: x[1], reverse=True)
            for theme, count in sorted_themes:
                if count > 0:
                    report.append(f"- {theme} ({count} mentions)\n")

        # Sample suggestions
        report.append(f"\n**Sample student suggestions**:\n")
        for i, response in enumerate(responses[:3], 1):
            if response and str(response).lower() not in ['no', 'nope', 'none']:
                report.append(f"{i}. \"{response}\"\n")

    report.append("\n")

    return report

def generate_school_insights(df):
    """Generate school and team insights"""
    report = []
    report.append("## 🏫 School & Team Insights\n\n")

    # Top schools by response
    report.append("### Top Schools by Response Rate\n")
    school_counts = df['Name of school/ college'].value_counts().head(5)
    for school, count in school_counts.items():
        pct = (count / len(df)) * 100
        report.append(f"- **{school}**: {count} responses ({pct:.1f}%)\n")

    report.append("\n")

    # Winning teams analysis
    report.append("### Winning Teams Analysis\n")
    winners = df[df['Is_Winning_Team'] == True]
    others = df[df['Is_Winning_Team'] == False]

    report.append(f"- **Winning team responses**: {len(winners)}\n")
    report.append(f"- **Teams**: Cookies, Wahid FC, I Use Arch BTW\n\n")

    if 'Overall_encoded' in df.columns:
        winners_satisfaction = winners['Overall_encoded'].mean()
        others_satisfaction = others['Overall_encoded'].mean()
        diff = winners_satisfaction - others_satisfaction

        report.append(f"**Satisfaction comparison**:\n")
        report.append(f"- Winning teams: {winners_satisfaction:.2f}/3.0\n")
        report.append(f"- Other teams: {others_satisfaction:.2f}/3.0\n")
        report.append(f"- Difference: {diff:+.2f}\n\n")

    # Recruitment channel effectiveness
    report.append("### Recruitment Channel Effectiveness\n")
    channel_col = 'Where did you hear about the event?'
    if channel_col in df.columns:
        channel_counts = df[channel_col].value_counts()
        for channel, count in channel_counts.items():
            pct = (count / len(df)) * 100
            report.append(f"- **{channel}**: {count} ({pct:.1f}%)\n")

    report.append("\n")

    return report

def generate_student_voice(df):
    """Generate student voice section with quotes"""
    report = []
    report.append("## 💬 Student Voice\n\n")

    # Positive quotes
    report.append("### Representative Positive Feedback\n")
    enjoyment_col = 'What was most enjoyable and what will you take away from the day?'
    if enjoyment_col in df.columns:
        responses = df[enjoyment_col].dropna().tolist()
        if len(responses) >= 5:
            # Select diverse quotes (first, middle, last few)
            selected = [responses[0], responses[len(responses)//3], responses[len(responses)//2]]
            for i, quote in enumerate(selected, 1):
                report.append(f"{i}. *\"{quote}\"*\n")

    report.append("\n")

    # Constructive feedback
    report.append("### Constructive Feedback\n")
    improvements_col = 'Are there any improvements that could be made? Any other comments.'
    if improvements_col in df.columns:
        responses = df[improvements_col].dropna().tolist()
        # Filter out generic "no" responses
        meaningful_responses = [r for r in responses if str(r).lower() not in ['no', 'nope', 'none', 'n/a']]
        if len(meaningful_responses) >= 3:
            for i, quote in enumerate(meaningful_responses[:3], 1):
                report.append(f"{i}. *\"{quote}\"*\n")

    report.append("\n")

    return report

def generate_recommendations():
    """Generate recommendations"""
    report = []
    report.append("## 💡 Recommendations\n\n")

    report.append("### For Future Hackathon Planning\n")
    report.append("1. **Maintain group work emphasis** - Highest satisfaction ratings (84.4% 'Fully')\n")
    report.append("2. **Consider extending time** - Multiple students requested more time for activities\n")
    report.append("3. **Enhance campus tour** - Lower satisfaction suggests room for improvement\n")
    report.append("4. **Optimize presentation sessions** - Already strong (70.1% 'Fully'), but can be refined\n")
    report.append("5. **Address logistical issues** - Food, timing, and clarity mentioned in feedback\n\n")

    report.append("### For Recruitment Strategy\n")
    report.append("1. **Leverage school/college channels** - Most effective recruitment method\n")
    report.append("2. **Target specialist maths schools** - High engagement and satisfaction\n")
    report.append("3. **Emphasize CV/experience benefits** - Strong motivator for students\n")
    report.append("4. **Highlight team/social aspects** - Consistently mentioned as enjoyable\n")
    report.append("5. **Follow up with interested students** - 67.5% likely to apply to Leeds CS\n\n")

    report.append("### For Leeds CS Promotion\n")
    report.append("1. **Build on positive hackathon experience** - Strong correlation with application likelihood\n")
    report.append("2. **Address location concerns** - Primary barrier to Leeds application\n")
    report.append("3. **Showcase AI and tools training** - High interest and satisfaction in these areas\n")
    report.append("4. **Maintain ambassador Q&A** - Direct interaction valued by students\n")
    report.append("5. **Create post-event engagement** - Continue relationship with interested students\n\n")

    return report

def main():
    """Main execution function"""
    print("=" * 60)
    print("EXECUTIVE SUMMARY GENERATION")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    df = load_data()
    print(f"Loaded {len(df)} responses")

    # Build executive summary
    print("Generating executive summary...")
    report_content = []

    report_content.append("# Hack for Humanity Hackathon - Executive Summary\n\n")
    report_content.append(f"**Event Date**: January 2026\n")
    report_content.append(f"**Analysis Date**: {pd.Timestamp.now().strftime('%Y-%m-%d')}\n")
    report_content.append(f"**Participants**: 94 students\n")
    report_content.append(f"**Survey Responses**: 77 (82% response rate)\n\n")

    report_content.append("---\n\n")

    # Generate sections
    report_content.extend(generate_key_metrics(df))
    report_content.extend(generate_highlights(df))
    report_content.extend(generate_improvements(df))
    report_content.extend(generate_school_insights(df))
    report_content.extend(generate_student_voice(df))
    report_content.extend(generate_recommendations())

    # Additional information
    report_content.append("---\n\n")
    report_content.append("## 📁 Additional Reports Available\n\n")
    report_content.append("Detailed analysis reports:\n")
    report_content.append("- `descriptive_statistics.md` - Comprehensive statistical breakdown\n")
    report_content.append("- `qualitative_themes.md` - Thematic analysis of open responses\n")
    report_content.append("- `school_analysis.md` - School-level comparisons\n")
    report_content.append("- `winning_teams_analysis.md` - Analysis of winning teams\n")
    report_content.append("- `correlation_analysis.md` - Predictive factors and relationships\n")
    report_content.append("- `statistical_methodology.md` - Statistical tests and validation\n\n")

    report_content.append("📊 **Visualizations**: Available in `/plots/` directory\n")
    report_content.append("📋 **Data Tables**: Available in `/tables/` directory\n\n")

    report_content.append("---\n\n")
    report_content.append("*Generated with comprehensive analysis of 77 student feedback responses*\n")

    # Save executive summary
    with open(OUTPUT_DIR / 'EXECUTIVE_SUMMARY.md', 'w') as f:
        f.writelines(report_content)

    # Create a README
    print("Creating README...")
    readme_content = []
    readme_content.append("# Hack for Humanity - Feedback Analysis\n\n")
    readme_content.append("This directory contains comprehensive analysis of student feedback from the Hack for Humanity hackathon event (January 2026).\n\n")
    readme_content.append("## 📊 Overview\n\n")
    readme_content.append(f"- **Participants**: 94 students\n")
    readme_content.append(f"- **Survey responses**: 77 (82% response rate)\n")
    readme_content.append(f"- **Analysis date**: {pd.Timestamp.now().strftime('%Y-%m-%d')}\n\n")

    readme_content.append("## 📁 Directory Structure\n\n")
    readme_content.append("```\n")
    readme_content.append("feedback_results/\n")
    readme_content.append("├── EXECUTIVE_SUMMARY.md      # Start here - comprehensive overview\n")
    readme_content.append("├── data/                     # Cleaned data and coding\n")
    readme_content.append("├── reports/                  # Detailed analysis reports\n")
    readme_content.append("├── plots/                    # All visualizations\n")
    readme_content.append("├── tables/                   # Statistical tables (CSV)\n")
    readme_content.append("└── scripts/                  # Analysis scripts\n")
    readme_content.append("```\n\n")

    readme_content.append("## 📄 Key Reports\n\n")
    readme_content.append("1. **EXECUTIVE_SUMMARY.md** - High-level findings and recommendations\n")
    readme_content.append("2. **reports/descriptive_statistics.md** - Detailed statistical breakdown\n")
    readme_content.append("3. **reports/winning_teams_analysis.md** - Analysis of winning teams\n")
    readme_content.append("4. **reports/qualitative_*.md** - Thematic analysis of open-ended responses\n")
    readme_content.append("5. **reports/correlation_analysis.md** - Predictive factors\n")
    readme_content.append("6. **reports/statistical_methodology.md** - Statistical rigor and tests\n\n")

    readme_content.append("## 📊 Visualizations\n\n")
    readme_content.append("- `/plots/distributions/` - Response distributions for all metrics\n")
    readme_content.append("- `/plots/correlations/` - Correlation heatmaps\n")
    readme_content.append("- `/plots/comparisons/` - School and team comparisons\n")
    readme_content.append("- `/plots/wordclouds/` - Word clouds from qualitative responses\n\n")

    readme_content.append("## 🔑 Key Findings\n\n")
    readme_content.append("- **63.6%** overall satisfaction ('Fully')\n")
    readme_content.append("- **84.4%** highly satisfied with group work/practical activities\n")
    readme_content.append("- **98.7%** now more familiar with hackathons\n")
    readme_content.append("- **67.5%** likely to apply to Leeds for Computer Science\n\n")

    readme_content.append("## 🎯 Winning Teams\n\n")
    readme_content.append("- Cookies\n")
    readme_content.append("- Wahid FC\n")
    readme_content.append("- I Use Arch BTW\n\n")

    readme_content.append("## 📧 Contact\n\n")
    readme_content.append("For questions about this analysis, please contact the AI Society team.\n")

    with open(OUTPUT_DIR / 'README.md', 'w') as f:
        f.writelines(readme_content)

    print("\n" + "=" * 60)
    print("EXECUTIVE SUMMARY COMPLETE!")
    print("=" * 60)
    print(f"\n📄 Executive Summary: {OUTPUT_DIR / 'EXECUTIVE_SUMMARY.md'}")
    print(f"📖 README: {OUTPUT_DIR / 'README.md'}")

if __name__ == "__main__":
    main()
