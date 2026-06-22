"""
Qualitative Analysis Script for Hackathon Feedback
Using Claude API for deep thematic analysis of open-ended responses

This script performs:
1. Thematic grouping of responses
2. Sentiment analysis
3. Unique insights identification
4. Motivation analysis
5. Improvement suggestions categorization
"""

import pandas as pd
import numpy as np
from pathlib import Path
import anthropic
import os
import json
from collections import Counter
import time

# Configuration
INPUT_FILE = Path("feedback_results/data/cleaned_feedback.csv")
OUTPUT_DIR = Path("feedback_results/reports")
DATA_DIR = Path("feedback_results/data")

# Initialize Anthropic client
try:
    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
except Exception as e:
    print(f"Warning: Could not initialize Anthropic client: {e}")
    print("Set ANTHROPIC_API_KEY environment variable to use Claude API")
    client = None

def load_data():
    """Load cleaned data"""
    return pd.read_csv(INPUT_FILE)

def analyze_with_claude(prompt, responses, model="claude-3-haiku-20240307"):
    """Use Claude to analyze qualitative responses"""
    if client is None:
        return None

    # Prepare responses text
    responses_text = "\n\n".join([f"Response {i+1}: {r}" for i, r in enumerate(responses) if pd.notna(r) and str(r).strip()])

    full_prompt = f"""{prompt}

Here are the responses to analyze:

{responses_text}

Please provide a structured analysis in JSON format."""

    try:
        message = client.messages.create(
            model=model,
            max_tokens=4096,
            messages=[
                {"role": "user", "content": full_prompt}
            ]
        )
        return message.content[0].text
    except Exception as e:
        print(f"Error calling Claude API: {e}")
        return None

def analyze_motivations(df):
    """Analyze reasons for attending"""
    print("Analyzing motivations for attending...")

    col = 'Reason for attending? Please tell us why you wanted to take part in the day.'
    responses = df[col].dropna().tolist()

    if not responses:
        return "No responses to analyze."

    prompt = """Analyze these student responses about why they attended the hackathon.

Please provide a JSON response with the following structure:
{
  "themes": [
    {
      "theme_name": "Name of theme",
      "description": "Brief description",
      "frequency": "Estimated number of responses",
      "example_quotes": ["quote 1", "quote 2"]
    }
  ],
  "key_motivations": ["motivation 1", "motivation 2", ...],
  "overall_sentiment": "positive/neutral/negative",
  "unique_insights": ["insight 1", "insight 2"]
}

Focus on identifying:
- Career/CV building motivations
- Subject interest
- University exploration
- Social/team experience
- Other motivations"""

    analysis = analyze_with_claude(prompt, responses)

    report = []
    report.append("# Motivation Analysis\n\n")
    report.append(f"**Total responses analyzed**: {len(responses)}\n\n")

    if analysis:
        report.append("## Claude Analysis\n\n")
        report.append("```json\n")
        report.append(analysis)
        report.append("\n```\n\n")

        try:
            # Try to parse JSON
            analysis_json = json.loads(analysis)
            report.append("## Summary of Themes\n\n")
            if 'themes' in analysis_json:
                for theme in analysis_json['themes']:
                    report.append(f"### {theme.get('theme_name', 'Unknown')}\n")
                    report.append(f"{theme.get('description', '')}\n\n")
                    if 'example_quotes' in theme:
                        report.append("**Example quotes:**\n")
                        for quote in theme['example_quotes']:
                            report.append(f"- \"{quote}\"\n")
                    report.append("\n")
        except json.JSONDecodeError:
            pass

    # Basic frequency analysis
    report.append("## Common Keywords\n\n")
    all_text = ' '.join([str(r).lower() for r in responses])
    keywords = ['cv', 'personal statement', 'experience', 'fun', 'team', 'learn', 'computer science',
                'university', 'career', 'skills', 'hackathon', 'challenge', 'problem']

    keyword_counts = {kw: all_text.count(kw) for kw in keywords if kw in all_text}
    keyword_counts = dict(sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True))

    for kw, count in keyword_counts.items():
        report.append(f"- **{kw}**: {count} mentions\n")

    report.append("\n## Sample Responses\n\n")
    for i, response in enumerate(responses[:10], 1):
        report.append(f"{i}. \"{response}\"\n")

    report.append("\n")

    # Save report
    with open(OUTPUT_DIR / 'motivation_analysis.md', 'w') as f:
        f.writelines(report)

    print(f"✓ Motivation analysis saved to {OUTPUT_DIR / 'motivation_analysis.md'}")
    return analysis

def analyze_enjoyment(df):
    """Analyze what students found most enjoyable"""
    print("Analyzing enjoyment and takeaways...")

    col = 'What was most enjoyable and what will you take away from the day?'
    responses = df[col].dropna().tolist()

    if not responses:
        return "No responses to analyze."

    prompt = """Analyze these student responses about what they found most enjoyable and what they'll take away.

Please provide a JSON response with the following structure:
{
  "themes": [
    {
      "theme_name": "Name of theme",
      "description": "Brief description",
      "frequency": "Estimated number of responses",
      "example_quotes": ["quote 1", "quote 2"]
    }
  ],
  "top_enjoyable_aspects": ["aspect 1", "aspect 2", ...],
  "key_takeaways": ["takeaway 1", "takeaway 2", ...],
  "sentiment": "positive/neutral/negative",
  "unique_insights": ["insight 1", "insight 2"]
}"""

    analysis = analyze_with_claude(prompt, responses)

    report = []
    report.append("# Enjoyment and Takeaways Analysis\n\n")
    report.append(f"**Total responses analyzed**: {len(responses)}\n\n")

    if analysis:
        report.append("## Claude Analysis\n\n")
        report.append("```json\n")
        report.append(analysis)
        report.append("\n```\n\n")

        try:
            analysis_json = json.loads(analysis)
            report.append("## Summary of What Students Enjoyed\n\n")
            if 'themes' in analysis_json:
                for theme in analysis_json['themes']:
                    report.append(f"### {theme.get('theme_name', 'Unknown')}\n")
                    report.append(f"{theme.get('description', '')}\n\n")
                    if 'example_quotes' in theme:
                        report.append("**Example quotes:**\n")
                        for quote in theme['example_quotes']:
                            report.append(f"- \"{quote}\"\n")
                    report.append("\n")
        except json.JSONDecodeError:
            pass

    # Keyword analysis
    report.append("## Common Keywords\n\n")
    all_text = ' '.join([str(r).lower() for r in responses])
    keywords = ['team', 'teamwork', 'group', 'problem', 'solving', 'creative', 'fun', 'challenge',
                'presentation', 'design', 'collaborate', 'skills', 'experience', 'campus', 'tour']

    keyword_counts = {kw: all_text.count(kw) for kw in keywords if kw in all_text}
    keyword_counts = dict(sorted(keyword_counts.items(), key=lambda x: x[1], reverse=True))

    for kw, count in keyword_counts.items():
        report.append(f"- **{kw}**: {count} mentions\n")

    report.append("\n## Sample Responses\n\n")
    for i, response in enumerate(responses[:10], 1):
        report.append(f"{i}. \"{response}\"\n")

    report.append("\n")

    with open(OUTPUT_DIR / 'enjoyment_analysis.md', 'w') as f:
        f.writelines(report)

    print(f"✓ Enjoyment analysis saved to {OUTPUT_DIR / 'enjoyment_analysis.md'}")
    return analysis

def analyze_improvements(df):
    """Analyze suggestions for improvement"""
    print("Analyzing improvement suggestions...")

    col = 'Are there any improvements that could be made? Any other comments.'
    responses = df[col].dropna().tolist()

    if not responses:
        return "No responses to analyze."

    prompt = """Analyze these student responses about improvements and additional comments.

Please provide a JSON response with the following structure:
{
  "improvement_categories": [
    {
      "category": "Category name (e.g., Logistics, Content, Timing)",
      "suggestions": ["suggestion 1", "suggestion 2"],
      "frequency": "Number of related responses",
      "priority": "high/medium/low"
    }
  ],
  "positive_comments": ["comment 1", "comment 2"],
  "actionable_items": ["action 1", "action 2"],
  "overall_sentiment": "positive/neutral/negative",
  "unique_insights": ["insight 1", "insight 2"]
}"""

    analysis = analyze_with_claude(prompt, responses)

    report = []
    report.append("# Improvement Suggestions Analysis\n\n")
    report.append(f"**Total responses analyzed**: {len(responses)}\n\n")

    if analysis:
        report.append("## Claude Analysis\n\n")
        report.append("```json\n")
        report.append(analysis)
        report.append("\n```\n\n")

        try:
            analysis_json = json.loads(analysis)
            report.append("## Improvement Categories\n\n")
            if 'improvement_categories' in analysis_json:
                for cat in analysis_json['improvement_categories']:
                    report.append(f"### {cat.get('category', 'Unknown')} (Priority: {cat.get('priority', 'N/A')})\n\n")
                    if 'suggestions' in cat:
                        for suggestion in cat['suggestions']:
                            report.append(f"- {suggestion}\n")
                    report.append("\n")

            if 'actionable_items' in analysis_json:
                report.append("## Actionable Items\n\n")
                for item in analysis_json['actionable_items']:
                    report.append(f"- [ ] {item}\n")
                report.append("\n")
        except json.JSONDecodeError:
            pass

    report.append("## All Improvement Responses\n\n")
    for i, response in enumerate(responses, 1):
        report.append(f"{i}. \"{response}\"\n")

    report.append("\n")

    with open(OUTPUT_DIR / 'improvement_analysis.md', 'w') as f:
        f.writelines(report)

    print(f"✓ Improvement analysis saved to {OUTPUT_DIR / 'improvement_analysis.md'}")
    return analysis

def analyze_barriers_to_leeds(df):
    """Analyze reasons for not applying to Leeds"""
    print("Analyzing barriers to Leeds application...")

    col = 'Reason for not applying to the University of Leeds.'
    responses = df[col].dropna().tolist()

    report = []
    report.append("# Barriers to Leeds Application\n\n")
    report.append(f"**Total responses provided**: {len(responses)} out of {len(df)} ({len(responses)/len(df)*100:.1f}%)\n\n")

    if len(responses) == 0:
        report.append("No specific barriers mentioned.\n")
        with open(OUTPUT_DIR / 'barriers_to_leeds.md', 'w') as f:
            f.writelines(report)
        return

    prompt = """Analyze these student responses about why they might not apply to the University of Leeds.

Please provide a JSON response with the following structure:
{
  "barrier_categories": [
    {
      "category": "Category name (e.g., Location, Course, Entry Requirements)",
      "reasons": ["reason 1", "reason 2"],
      "frequency": "Number of related responses"
    }
  ],
  "common_barriers": ["barrier 1", "barrier 2", ...],
  "addressable_barriers": ["barrier 1", "barrier 2"],
  "unique_insights": ["insight 1", "insight 2"]
}"""

    analysis = analyze_with_claude(prompt, responses)

    if analysis:
        report.append("## Claude Analysis\n\n")
        report.append("```json\n")
        report.append(analysis)
        report.append("\n```\n\n")

        try:
            analysis_json = json.loads(analysis)
            report.append("## Barrier Categories\n\n")
            if 'barrier_categories' in analysis_json:
                for cat in analysis_json['barrier_categories']:
                    report.append(f"### {cat.get('category', 'Unknown')}\n\n")
                    if 'reasons' in cat:
                        for reason in cat['reasons']:
                            report.append(f"- {reason}\n")
                    report.append(f"\n**Frequency**: ~{cat.get('frequency', 'Unknown')} responses\n\n")
        except json.JSONDecodeError:
            pass

    report.append("## All Barrier Responses\n\n")
    for i, response in enumerate(responses, 1):
        report.append(f"{i}. \"{response}\"\n")

    report.append("\n")

    with open(OUTPUT_DIR / 'barriers_to_leeds.md', 'w') as f:
        f.writelines(report)

    print(f"✓ Barriers analysis saved to {OUTPUT_DIR / 'barriers_to_leeds.md'}")
    return analysis

def create_thematic_coding_dataset(df):
    """Create a dataset with thematic codes for each response"""
    print("Creating thematic coding dataset...")

    # This would ideally use Claude to code each response, but to save API calls,
    # we'll create a basic structure that can be enhanced manually
    thematic_df = df[['ID', 'Team Name', 'Name of school/ college', 'Is_Winning_Team']].copy()

    # Add qualitative columns
    qual_cols = [
        'Reason for attending? Please tell us why you wanted to take part in the day.',
        'What was most enjoyable and what will you take away from the day?',
        'Are there any improvements that could be made? Any other comments.'
    ]

    for col in qual_cols:
        if col in df.columns:
            thematic_df[col] = df[col]

    # Save
    thematic_df.to_csv(DATA_DIR / 'thematic_coding.csv', index=False)
    print(f"✓ Thematic coding dataset saved to {DATA_DIR / 'thematic_coding.csv'}")

def generate_summary_report(df):
    """Generate overall qualitative summary"""
    print("Generating qualitative summary...")

    report = []
    report.append("# Qualitative Analysis Summary\n\n")
    report.append(f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

    # Response counts
    reason_count = df['Reason for attending? Please tell us why you wanted to take part in the day.'].notna().sum()
    enjoyment_count = df['What was most enjoyable and what will you take away from the day?'].notna().sum()
    improvements_count = df['Are there any improvements that could be made? Any other comments.'].notna().sum()
    barriers_count = df['Reason for not applying to the University of Leeds.'].notna().sum()

    report.append("## Response Rates for Qualitative Questions\n\n")
    report.append(f"- **Reason for attending**: {reason_count}/{len(df)} ({reason_count/len(df)*100:.1f}%)\n")
    report.append(f"- **Most enjoyable/takeaways**: {enjoyment_count}/{len(df)} ({enjoyment_count/len(df)*100:.1f}%)\n")
    report.append(f"- **Improvements/comments**: {improvements_count}/{len(df)} ({improvements_count/len(df)*100:.1f}%)\n")
    report.append(f"- **Barriers to Leeds**: {barriers_count}/{len(df)} ({barriers_count/len(df)*100:.1f}%)\n\n")

    report.append("## Key Insights\n\n")
    report.append("Detailed analyses have been generated for each qualitative field:\n\n")
    report.append("1. **Motivation Analysis** - Why students attended\n")
    report.append("2. **Enjoyment Analysis** - What students found valuable\n")
    report.append("3. **Improvement Analysis** - Suggestions for future events\n")
    report.append("4. **Barriers Analysis** - Reasons for not applying to Leeds\n\n")

    report.append("See individual reports for detailed thematic analysis.\n")

    with open(OUTPUT_DIR / 'qualitative_summary.md', 'w') as f:
        f.writelines(report)

    print(f"✓ Qualitative summary saved to {OUTPUT_DIR / 'qualitative_summary.md'}")

def main():
    """Main execution function"""
    print("=" * 60)
    print("QUALITATIVE ANALYSIS (LLM-BASED)")
    print("=" * 60)

    if client is None:
        print("\nWARNING: Claude API not available. Analysis will be limited.")
        print("Set ANTHROPIC_API_KEY environment variable to enable full analysis.\n")

    # Load data
    print("\nLoading data...")
    df = load_data()
    print(f"Loaded {len(df)} responses")

    # Perform analyses
    if client:
        analyze_motivations(df)
        time.sleep(1)  # Rate limiting
        analyze_enjoyment(df)
        time.sleep(1)
        analyze_improvements(df)
        time.sleep(1)
        analyze_barriers_to_leeds(df)
    else:
        print("\nSkipping Claude API analyses - API key not available")

    # Create thematic coding dataset
    create_thematic_coding_dataset(df)

    # Generate summary
    generate_summary_report(df)

    print("\n" + "=" * 60)
    print("QUALITATIVE ANALYSIS COMPLETE!")
    print("=" * 60)
    print(f"\nReports saved to: {OUTPUT_DIR}/")

if __name__ == "__main__":
    main()
