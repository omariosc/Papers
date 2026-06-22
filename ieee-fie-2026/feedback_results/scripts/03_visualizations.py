"""
Visualization Script for Hackathon Feedback Analysis

This script generates:
1. Distribution charts for all rating scales
2. Correlation heatmaps
3. School and team comparison charts
4. Word clouds for qualitative responses
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Configuration
INPUT_FILE = Path("feedback_results/data/cleaned_feedback.csv")
PLOTS_DIR = Path("feedback_results/plots")
DIST_DIR = PLOTS_DIR / "distributions"
CORR_DIR = PLOTS_DIR / "correlations"
COMP_DIR = PLOTS_DIR / "comparisons"
WC_DIR = PLOTS_DIR / "wordclouds"

# Styling
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Ordinal encodings
SATISFACTION_SCALE = {'Fully': 3, 'Partly': 2, 'Not really': 1}
AGREEMENT_SCALE = {'Strongly agree': 4, 'Agree': 3, 'Disagree': 2, 'Strongly disagree': 1}
LIKELIHOOD_SCALE = {'Very likely': 4, 'Quite Likely': 3, 'Not very likely': 2, 'Very unlikely': 1}

def load_data():
    """Load cleaned data"""
    df = pd.read_csv(INPUT_FILE)

    # Encode ordinal columns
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

def create_distribution_charts(df):
    """Create distribution charts for all rating scales"""
    print("Creating distribution charts...")

    # 1. Session ratings
    session_cols = ['Overall', 'Group work/ practical activity', 'Presenting/ sharing work',
                    'Campus Tour', 'Ambassador Q&A']

    fig, axes = plt.subplots(2, 3, figsize=(18, 10))
    fig.suptitle('Session Ratings Distribution', fontsize=16, fontweight='bold')
    axes = axes.flatten()

    for idx, col in enumerate(session_cols):
        if col not in df.columns:
            continue

        counts = df[col].value_counts()
        order = ['Fully', 'Partly', 'Not really']
        counts = counts.reindex(order, fill_value=0)

        axes[idx].bar(range(len(counts)), counts.values, color=['#2ecc71', '#f39c12', '#e74c3c'])
        axes[idx].set_xticks(range(len(counts)))
        axes[idx].set_xticklabels(counts.index, rotation=45, ha='right')
        axes[idx].set_ylabel('Count')
        axes[idx].set_title(col, fontweight='bold')
        axes[idx].grid(axis='y', alpha=0.3)

        # Add percentages on bars
        total = counts.sum()
        for i, (val, count) in enumerate(zip(counts.index, counts.values)):
            if count > 0:
                pct = (count / total) * 100
                axes[idx].text(i, count, f'{count}\n({pct:.1f}%)', ha='center', va='bottom')

    # Hide extra subplot
    axes[-1].axis('off')

    plt.tight_layout()
    plt.savefig(DIST_DIR / 'session_ratings_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()

    # 2. Learning outcomes
    learning_cols = [
        'I have a better understanding of computer science courses at Leeds',
        'I am more familiar with a hackathon event',
        'I feel more confident using Canva/ Figma/ Powerpoint/ GenAI Tools',
        'I am more familiar with The University of Leeds campus',
        'I have a better understanding of AI',
        'I feel more confident working creatively'
    ]

    fig, axes = plt.subplots(3, 2, figsize=(14, 15))
    fig.suptitle('Learning Outcomes Distribution', fontsize=16, fontweight='bold')
    axes = axes.flatten()

    for idx, col in enumerate(learning_cols):
        if col not in df.columns:
            continue

        counts = df[col].value_counts()
        order = ['Strongly agree', 'Agree', 'Disagree', 'Strongly disagree']
        counts = counts.reindex(order, fill_value=0)

        colors = ['#27ae60', '#95a5a6', '#e67e22', '#c0392b']
        axes[idx].bar(range(len(counts)), counts.values, color=colors)
        axes[idx].set_xticks(range(len(counts)))
        axes[idx].set_xticklabels(counts.index, rotation=45, ha='right')
        axes[idx].set_ylabel('Count')

        # Shorten title
        short_title = col.replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')
        axes[idx].set_title(short_title, fontweight='bold', fontsize=10)
        axes[idx].grid(axis='y', alpha=0.3)

        # Add percentages
        total = counts.sum()
        for i, count in enumerate(counts.values):
            if count > 0:
                pct = (count / total) * 100
                axes[idx].text(i, count, f'{count}\n({pct:.1f}%)', ha='center', va='bottom', fontsize=8)

    plt.tight_layout()
    plt.savefig(DIST_DIR / 'learning_outcomes_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()

    # 3. Application likelihood
    likelihood_cols = [
        'apply for a Computer Science degree',
        'apply for a STEM degree using Maths & Physics',
        'apply for a Computer Science degree at the University of Leeds',
        'apply for a STEM degree at the University of Leeds',
        'apply for a Degree Apprenticeship/ alternative option to university'
    ]

    fig, axes = plt.subplots(3, 2, figsize=(14, 15))
    fig.suptitle('Application Likelihood Distribution', fontsize=16, fontweight='bold')
    axes = axes.flatten()

    for idx, col in enumerate(likelihood_cols):
        if col not in df.columns:
            continue

        counts = df[col].value_counts()
        order = ['Very likely', 'Quite Likely', 'Not very likely', 'Very unlikely']
        counts = counts.reindex(order, fill_value=0)

        colors = ['#2ecc71', '#3498db', '#f39c12', '#e74c3c']
        axes[idx].bar(range(len(counts)), counts.values, color=colors)
        axes[idx].set_xticks(range(len(counts)))
        axes[idx].set_xticklabels(counts.index, rotation=45, ha='right')
        axes[idx].set_ylabel('Count')

        short_title = col.replace('apply for a ', '').replace('apply for ', '')
        axes[idx].set_title(short_title, fontweight='bold', fontsize=9)
        axes[idx].grid(axis='y', alpha=0.3)

        # Add percentages
        total = counts.sum()
        for i, count in enumerate(counts.values):
            if count > 0:
                pct = (count / total) * 100
                axes[idx].text(i, count, f'{count}\n({pct:.1f}%)', ha='center', va='bottom', fontsize=8)

    axes[-1].axis('off')

    plt.tight_layout()
    plt.savefig(DIST_DIR / 'application_likelihood_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()

    # 4. School distribution
    fig, ax = plt.subplots(figsize=(12, 6))
    school_counts = df['Name of school/ college'].value_counts()
    ax.barh(range(len(school_counts)), school_counts.values, color='steelblue')
    ax.set_yticks(range(len(school_counts)))
    ax.set_yticklabels(school_counts.index)
    ax.set_xlabel('Number of Responses')
    ax.set_title('Response Distribution by School/College', fontweight='bold', fontsize=14)
    ax.grid(axis='x', alpha=0.3)

    # Add counts on bars
    for i, count in enumerate(school_counts.values):
        ax.text(count, i, f' {count}', va='center', fontweight='bold')

    plt.tight_layout()
    plt.savefig(DIST_DIR / 'school_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()

    # 5. Team size distribution
    fig, ax = plt.subplots(figsize=(10, 6))
    team_counts = df['Team Name'].value_counts()
    team_size_dist = team_counts.value_counts().sort_index()
    ax.bar(team_size_dist.index, team_size_dist.values, color='coral')
    ax.set_xlabel('Team Size (Number of Responses per Team)')
    ax.set_ylabel('Number of Teams')
    ax.set_title('Team Size Distribution', fontweight='bold', fontsize=14)
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig(DIST_DIR / 'team_size_distribution.png', dpi=300, bbox_inches='tight')
    plt.close()

    print("✓ Distribution charts created")

def create_correlation_heatmaps(df):
    """Create correlation heatmaps"""
    print("Creating correlation heatmaps...")

    # 1. Satisfaction vs Learning Outcomes
    session_encoded = [col for col in df.columns if col.endswith('_encoded') and any(s in col for s in ['Overall', 'Group work', 'Presenting', 'Campus', 'Ambassador'])]
    learning_encoded = [col for col in df.columns if col.endswith('_encoded') and any(l in col for l in ['understanding', 'familiar', 'confident'])]

    if session_encoded and learning_encoded:
        corr_matrix = df[session_encoded + learning_encoded].corr(method='spearman')

        fig, ax = plt.subplots(figsize=(14, 12))
        sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', center=0,
                    square=True, linewidths=0.5, cbar_kws={"shrink": 0.8}, ax=ax)
        ax.set_title('Correlation: Session Ratings vs Learning Outcomes', fontweight='bold', fontsize=14)

        # Clean labels
        xlabels = [label.get_text().replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')[:40] for label in ax.get_xticklabels()]
        ylabels = [label.get_text().replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '')[:40] for label in ax.get_yticklabels()]
        ax.set_xticklabels(xlabels, rotation=45, ha='right', fontsize=8)
        ax.set_yticklabels(ylabels, rotation=0, fontsize=8)

        plt.tight_layout()
        plt.savefig(CORR_DIR / 'correlation_satisfaction_learning.png', dpi=300, bbox_inches='tight')
        plt.close()

    # 2. Learning Outcomes vs Application Likelihood
    likelihood_encoded = [col for col in df.columns if col.endswith('_encoded') and 'apply' in col]

    if learning_encoded and likelihood_encoded:
        corr_matrix = df[learning_encoded + likelihood_encoded].corr(method='spearman')

        fig, ax = plt.subplots(figsize=(12, 10))
        sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='viridis', center=0,
                    square=True, linewidths=0.5, cbar_kws={"shrink": 0.8}, ax=ax)
        ax.set_title('Correlation: Learning Outcomes vs Application Likelihood', fontweight='bold', fontsize=14)

        xlabels = [label.get_text().replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '').replace('apply for a ', '').replace('apply for ', '')[:35] for label in ax.get_xticklabels()]
        ylabels = [label.get_text().replace('_encoded', '').replace('I have a better understanding of ', '').replace('I am more familiar with ', '').replace('I feel more confident ', '').replace('apply for a ', '').replace('apply for ', '')[:35] for label in ax.get_yticklabels()]
        ax.set_xticklabels(xlabels, rotation=45, ha='right', fontsize=8)
        ax.set_yticklabels(ylabels, rotation=0, fontsize=8)

        plt.tight_layout()
        plt.savefig(CORR_DIR / 'correlation_learning_application.png', dpi=300, bbox_inches='tight')
        plt.close()

    print("✓ Correlation heatmaps created")

def create_comparison_charts(df):
    """Create school and team comparison charts"""
    print("Creating comparison charts...")

    # 1. Overall satisfaction by school (top schools only)
    top_schools = df['Name of school/ college'].value_counts().head(6).index
    df_top_schools = df[df['Name of school/ college'].isin(top_schools)]

    if 'Overall_encoded' in df_top_schools.columns:
        fig, ax = plt.subplots(figsize=(12, 6))
        school_satisfaction = df_top_schools.groupby('Name of school/ college')['Overall_encoded'].mean().sort_values(ascending=False)
        ax.barh(range(len(school_satisfaction)), school_satisfaction.values, color='teal')
        ax.set_yticks(range(len(school_satisfaction)))
        ax.set_yticklabels(school_satisfaction.index)
        ax.set_xlabel('Mean Satisfaction Score (1-3)')
        ax.set_title('Overall Satisfaction by School (Top 6 Schools)', fontweight='bold', fontsize=14)
        ax.axvline(df['Overall_encoded'].mean(), color='red', linestyle='--', label='Overall Mean', linewidth=2)
        ax.legend()
        ax.grid(axis='x', alpha=0.3)

        # Add scores on bars
        for i, score in enumerate(school_satisfaction.values):
            ax.text(score, i, f' {score:.2f}', va='center', fontweight='bold')

        plt.tight_layout()
        plt.savefig(COMP_DIR / 'satisfaction_by_school.png', dpi=300, bbox_inches='tight')
        plt.close()

    # 2. Winning teams vs Others
    df['Team_Category'] = df['Is_Winning_Team'].map({True: 'Winning Teams', False: 'Other Teams'})

    if 'Overall_encoded' in df.columns:
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('Winning Teams vs Other Teams Comparison', fontsize=16, fontweight='bold')

        # Overall satisfaction
        ax = axes[0, 0]
        satisfaction_comparison = df.groupby('Team_Category')['Overall_encoded'].mean()
        ax.bar(satisfaction_comparison.index, satisfaction_comparison.values, color=['#FFD700', '#C0C0C0'])
        ax.set_ylabel('Mean Score (1-3)')
        ax.set_title('Overall Satisfaction', fontweight='bold')
        ax.grid(axis='y', alpha=0.3)
        for i, (cat, score) in enumerate(satisfaction_comparison.items()):
            ax.text(i, score, f'{score:.2f}', ha='center', va='bottom', fontweight='bold')

        # Learning outcome - hackathon familiarity
        ax = axes[0, 1]
        if 'I am more familiar with a hackathon event_encoded' in df.columns:
            learning_comparison = df.groupby('Team_Category')['I am more familiar with a hackathon event_encoded'].mean()
            ax.bar(learning_comparison.index, learning_comparison.values, color=['#FFD700', '#C0C0C0'])
            ax.set_ylabel('Mean Score (1-4)')
            ax.set_title('Hackathon Familiarity', fontweight='bold')
            ax.grid(axis='y', alpha=0.3)
            for i, (cat, score) in enumerate(learning_comparison.items()):
                ax.text(i, score, f'{score:.2f}', ha='center', va='bottom', fontweight='bold')

        # Application to Leeds CS
        ax = axes[1, 0]
        if 'apply for a Computer Science degree at the University of Leeds_encoded' in df.columns:
            app_comparison = df.groupby('Team_Category')['apply for a Computer Science degree at the University of Leeds_encoded'].mean()
            ax.bar(app_comparison.index, app_comparison.values, color=['#FFD700', '#C0C0C0'])
            ax.set_ylabel('Mean Score (1-4)')
            ax.set_title('Likelihood to Apply to Leeds CS', fontweight='bold')
            ax.grid(axis='y', alpha=0.3)
            for i, (cat, score) in enumerate(app_comparison.items()):
                ax.text(i, score, f'{score:.2f}', ha='center', va='bottom', fontweight='bold')

        # Creative confidence
        ax = axes[1, 1]
        if 'I feel more confident working creatively_encoded' in df.columns:
            creative_comparison = df.groupby('Team_Category')['I feel more confident working creatively_encoded'].mean()
            ax.bar(creative_comparison.index, creative_comparison.values, color=['#FFD700', '#C0C0C0'])
            ax.set_ylabel('Mean Score (1-4)')
            ax.set_title('Creative Confidence', fontweight='bold')
            ax.grid(axis='y', alpha=0.3)
            for i, (cat, score) in enumerate(creative_comparison.items()):
                ax.text(i, score, f'{score:.2f}', ha='center', va='bottom', fontweight='bold')

        plt.tight_layout()
        plt.savefig(COMP_DIR / 'winning_teams_comparison.png', dpi=300, bbox_inches='tight')
        plt.close()

    print("✓ Comparison charts created")

def create_wordclouds(df):
    """Create word clouds for qualitative responses"""
    print("Creating word clouds...")

    qualitative_cols = [
        ('Reason for attending? Please tell us why you wanted to take part in the day.', 'reason_for_attending'),
        ('What was most enjoyable and what will you take away from the day?', 'most_enjoyable'),
        ('Are there any improvements that could be made? Any other comments.', 'improvements')
    ]

    for col, filename in qualitative_cols:
        if col not in df.columns:
            continue

        # Combine all responses
        text = ' '.join(df[col].dropna().astype(str))

        if len(text.strip()) > 0:
            # Create word cloud
            wordcloud = WordCloud(width=1600, height=800, background_color='white',
                                  colormap='viridis', max_words=100, relative_scaling=0.5,
                                  min_font_size=10).generate(text)

            fig, ax = plt.subplots(figsize=(16, 8))
            ax.imshow(wordcloud, interpolation='bilinear')
            ax.axis('off')
            title = col.replace('?', '').replace('.', '')
            ax.set_title(title, fontsize=16, fontweight='bold', pad=20)

            plt.tight_layout()
            plt.savefig(WC_DIR / f'wordcloud_{filename}.png', dpi=300, bbox_inches='tight')
            plt.close()

    print("✓ Word clouds created")

def main():
    """Main execution function"""
    print("=" * 60)
    print("VISUALIZATION GENERATION")
    print("=" * 60)

    # Load data
    print("\nLoading data...")
    df = load_data()
    print(f"Loaded {len(df)} responses")

    # Create visualizations
    create_distribution_charts(df)
    create_correlation_heatmaps(df)
    create_comparison_charts(df)
    create_wordclouds(df)

    print("\n" + "=" * 60)
    print("VISUALIZATION GENERATION COMPLETE!")
    print("=" * 60)
    print(f"\nPlots saved to:")
    print(f"  - {DIST_DIR}/")
    print(f"  - {CORR_DIR}/")
    print(f"  - {COMP_DIR}/")
    print(f"  - {WC_DIR}/")

if __name__ == "__main__":
    main()
