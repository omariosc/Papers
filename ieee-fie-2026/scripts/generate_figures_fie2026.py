#!/usr/bin/env python3
"""
Generate IEEE FIE 2026 Conference Paper Figures
Professional PDFs with embedded Type 42 fonts

All figures use DejaVu Serif (bundled with matplotlib, embedded as TrueType)
Output: 600 DPI PDF, muted colors with grayscale-safe design, IEEE-compliant

Colors chosen to remain distinguishable when printed in grayscale.
Hatching/patterns used where needed for additional accessibility.
"""

import matplotlib.pyplot as plt
import matplotlib
import numpy as np

# ============================================================================
# CRITICAL: IEEE-Compliant Font Embedding Settings
# ============================================================================
matplotlib.rcParams['pdf.fonttype'] = 42  # Type 42 = TrueType embedding
matplotlib.rcParams['ps.fonttype'] = 42
matplotlib.rcParams['pdf.use14corefonts'] = False  # Force embedding
matplotlib.rcParams['svg.fonttype'] = 'none'
matplotlib.rcParams['axes.unicode_minus'] = False

# Use serif fonts to match paper body (Times Roman)
matplotlib.rcParams['font.family'] = 'serif'
matplotlib.rcParams['font.serif'] = ['DejaVu Serif', 'Liberation Serif', 'Times New Roman']
matplotlib.rcParams['font.size'] = 8
matplotlib.rcParams['axes.labelsize'] = 8
matplotlib.rcParams['xtick.labelsize'] = 8
matplotlib.rcParams['ytick.labelsize'] = 8
matplotlib.rcParams['legend.fontsize'] = 8

# Output directory
import os
OUTPUT_DIR = '../figures'
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================================================================
# FIGURE 1: School Distribution (Horizontal Bar Chart)
# ============================================================================
def create_figure1_school_distribution():
    """Shows diversity of participants across 12 schools, color-coded by UK school type"""
    from matplotlib.patches import Patch

    # Anonymized labels and response counts
    schools = [
        'School A',   # Greenhead College - Sixth Form College
        'School B',   # Leeds Mathematics School - Specialist
        'School C',   # Wyke Sixth Form College - Sixth Form College
        'School D',   # Notre Dame Catholic SF - Sixth Form College
        'School E',   # Allerton High School - High School
        'School F',   # Abbey Grange CofE Academy - Academy
        'School G',   # Allerton Grange SF - Sixth Form College
        'School H',   # Lmas - Other
        'School I',   # Horsforth School - High School
        'School J',   # Ripley St. Thomas SF - Sixth Form College
        'School K',   # Lawnswood School - High School
        'School L',   # Pudsey Grammar School - Grammar
    ]
    counts = [26, 11, 10, 8, 6, 5, 4, 2, 2, 1, 1, 1]

    # UK school type categories
    # Sixth Form College: post-16 institution (ages 16-19)
    # High School/Academy: non-selective state secondary school
    # Specialist: school with particular academic focus
    # Grammar: academically selective secondary school
    # Other: unclassified
    types = [
        'Sixth Form College',   # A
        'Specialist',           # B
        'Sixth Form College',   # C
        'Sixth Form College',   # D
        'High School/Academy',  # E
        'High School/Academy',  # F
        'Sixth Form College',   # G
        'Other',                # H
        'High School/Academy',  # I
        'Sixth Form College',   # J
        'High School/Academy',  # K
        'Grammar',              # L
    ]

    # Muted colors with distinct grayscale equivalents (IEEE-compliant)
    type_styles = {
        'Sixth Form College':  {'color': '#4682B4', 'hatch': ''},
        'High School/Academy': {'color': '#CD5C5C', 'hatch': ''},
        'Specialist':          {'color': '#2F6B6B', 'hatch': '///'},
        'Grammar':             {'color': '#DAA520', 'hatch': ''},
        'Other':               {'color': '#A9A9A9', 'hatch': '///'},
    }

    fig, ax = plt.subplots(figsize=(3.5, 3.8))

    y_pos = np.arange(len(schools))
    for i, (school, count, stype) in enumerate(zip(schools, counts, types)):
        style = type_styles[stype]
        ax.barh(y_pos[i], count, color=style['color'], hatch=style['hatch'],
                edgecolor='black', linewidth=0.5)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(schools, fontsize=7)
    ax.set_xlabel('Number of Responses')
    ax.set_xlim(0, 30)
    ax.grid(axis='x', linestyle=':', alpha=0.3, color='gray')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Legend for school types
    legend_order = ['Sixth Form College', 'High School/Academy', 'Specialist', 'Grammar', 'Other']
    legend_elements = [
        Patch(facecolor=type_styles[t]['color'], hatch=type_styles[t]['hatch'],
              edgecolor='black', label=t)
        for t in legend_order
    ]
    ax.legend(handles=legend_elements, loc='upper right', frameon=True,
              edgecolor='black', fontsize=6, title='School Type', title_fontsize=6)

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/figure1_school_distribution.pdf',
                format='pdf', dpi=600, bbox_inches='tight')
    print("✓ Created figure1_school_distribution.pdf")
    plt.close()


# ============================================================================
# FIGURE 2: Session Satisfaction Ratings (Stacked Horizontal Bars)
# ============================================================================
def create_figure2_session_satisfaction():
    """Shows satisfaction ratings for 5 event sessions (3-point Likert)"""
    sessions = [
        'Group work/\npractical activity',
        'Presenting/\nsharing work',
        'Overall',
        'Ambassador Q&A',
        'Campus Tour'
    ]

    # Data from descriptive_statistics.md (percentages)
    fully = [84.4, 70.1, 63.6, 61.0, 59.7]
    partly = [11.7, 27.3, 35.1, 33.8, 35.1]
    not_really = [3.9, 2.6, 1.3, 5.2, 5.2]

    fig, ax = plt.subplots(figsize=(3.5, 2.5))

    y_pos = np.arange(len(sessions))

    # Stacked bars (intuitive: green=good, amber=partial, red=negative)
    bars1 = ax.barh(y_pos, fully, color='#2E6B4F', edgecolor='black', linewidth=0.5, label='Fully')
    bars2 = ax.barh(y_pos, partly, left=fully, color='#F4C542', edgecolor='black', linewidth=0.5, label='Partly')
    bars3 = ax.barh(y_pos, not_really, left=np.array(fully)+np.array(partly),
                    color='#C94C4C', edgecolor='black', linewidth=0.5, label='Not really')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(sessions, fontsize=7)
    ax.set_xlabel('Percentage (%)')
    ax.set_xlim(0, 100)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), frameon=True,
              edgecolor='black', fontsize=7, ncol=3)
    ax.grid(axis='x', linestyle=':', alpha=0.3, color='gray')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/figure2_session_satisfaction.pdf',
                format='pdf', dpi=600, bbox_inches='tight')
    print("✓ Created figure2_session_satisfaction.pdf")
    plt.close()


# ============================================================================
# FIGURE 3: Learning Outcomes (Stacked Horizontal Bars)
# ============================================================================
def create_figure3_learning_outcomes():
    """Shows learning outcome agreement percentages (4-point Likert)"""

    outcomes = [
        'Hackathon\nfamiliarity',
        'Campus\nfamiliarity',
        'CS courses\nknowledge',
        'Creative\nconfidence',
        'Tool\nconfidence',
        'AI\nunderstanding'
    ]

    # Data from descriptive_statistics.md
    # Strongly agree + Agree percentages
    strongly_agree = [51.9, 45.5, 35.1, 48.1, 49.4, 36.4]
    agree = [46.8, 51.9, 62.3, 46.8, 42.9, 51.9]
    disagree = [1.3, 2.6, 1.3, 5.2, 6.5, 9.1]
    strongly_disagree = [0.0, 0.0, 1.3, 0.0, 1.3, 2.6]

    fig, ax = plt.subplots(figsize=(3.5, 3.0))

    y_pos = np.arange(len(outcomes))

    # Diverging green-red scale for agreement levels
    bars1 = ax.barh(y_pos, strongly_agree, color='#1B5E20', edgecolor='black',
                    linewidth=0.5, label='Strongly agree')
    bars2 = ax.barh(y_pos, agree, left=strongly_agree, color='#66BB6A',
                    edgecolor='black', linewidth=0.5, label='Agree')
    bars3 = ax.barh(y_pos, disagree,
                    left=np.array(strongly_agree)+np.array(agree),
                    color='#EF9A9A', edgecolor='black', linewidth=0.5, label='Disagree')
    bars4 = ax.barh(y_pos, strongly_disagree,
                    left=np.array(strongly_agree)+np.array(agree)+np.array(disagree),
                    color='#B71C1C', edgecolor='black', linewidth=0.5, label='Strongly disagree')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(outcomes, fontsize=7)
    ax.set_xlabel('Percentage (%)')
    ax.set_xlim(0, 100)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.18), frameon=True,
              edgecolor='black', fontsize=6, ncol=4)
    ax.grid(axis='x', linestyle=':', alpha=0.3, color='gray')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/figure3_learning_outcomes.pdf',
                format='pdf', dpi=600, bbox_inches='tight')
    print("✓ Created figure3_learning_outcomes.pdf")
    plt.close()


# ============================================================================
# FIGURE 4: Application Likelihood (Stacked Horizontal Bars)
# ============================================================================
def create_figure4_application_likelihood():
    """Shows application intentions for CS degrees (4-point Likert)"""

    applications = [
        'CS degree\n(general)',
        'Host inst.\nCS',
        'Host inst.\nSTEM'
    ]

    # Data from descriptive_statistics.md
    very_likely = [29.9, 7.8, 9.1]
    quite_likely = [37.7, 31.2, 40.3]
    not_very_likely = [24.7, 45.5, 37.7]
    very_unlikely = [7.8, 15.6, 13.0]

    fig, ax = plt.subplots(figsize=(3.5, 2.0))

    y_pos = np.arange(len(applications))

    bars1 = ax.barh(y_pos, very_likely, color='#1B5E20', edgecolor='black',
                    linewidth=0.5, label='Very likely')
    bars2 = ax.barh(y_pos, quite_likely, left=very_likely, color='#66BB6A',
                    edgecolor='black', linewidth=0.5, label='Quite likely')
    bars3 = ax.barh(y_pos, not_very_likely,
                    left=np.array(very_likely)+np.array(quite_likely),
                    color='#EF9A9A', edgecolor='black', linewidth=0.5, label='Not very likely')
    bars4 = ax.barh(y_pos, very_unlikely,
                    left=np.array(very_likely)+np.array(quite_likely)+np.array(not_very_likely),
                    color='#B71C1C', edgecolor='black', linewidth=0.5, label='Very unlikely')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(applications, fontsize=7)
    ax.set_xlabel('Percentage (%)')
    ax.set_xlim(0, 100)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.22), frameon=True,
              edgecolor='black', fontsize=6, ncol=4)
    ax.grid(axis='x', linestyle=':', alpha=0.3, color='gray')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/figure4_application_likelihood.pdf',
                format='pdf', dpi=600, bbox_inches='tight')
    print("✓ Created figure4_application_likelihood.pdf")
    plt.close()


# ============================================================================
# FIGURE 5: Winning Teams vs Others (Grouped Bars with Error Bars)
# ============================================================================
def create_figure5_winners_comparison():
    """Compares winners (n=11) vs others (n=66) on key metrics
    Shows means with 95% CI error bars"""

    outcomes = [
        'Overall\nsatisf.',
        'Creative\nconfid.',
        'AI\nunderst.',
        'CS courses\nknowl.',
        'Hackathon\nfamiliar.'
    ]

    # Data from winning_teams_analysis.md
    # Scale: satisfaction (3-point), others (4-point)
    winners_means = [2.909, 3.91, 3.64, 3.73, 3.82]
    others_means = [2.576, 3.35, 3.15, 3.24, 3.45]

    # Approximate 95% CI (±1.96*SE) from SD and n
    # Winners n=11, Others n=66
    winners_se = [0.091, 0.15, 0.15, 0.15, 0.12]  # Approximated from SD/√n
    others_se = [0.065, 0.11, 0.12, 0.11, 0.10]

    winners_ci = [1.96*se for se in winners_se]
    others_ci = [1.96*se for se in others_se]

    # P-values from analysis
    p_values = [0.044, 0.003, 0.020, 0.005, 0.034]
    sig_labels = ['*', '**', '*', '**', '*']  # * p<0.05, ** p<0.01

    fig, ax = plt.subplots(figsize=(3.5, 2.8))

    x = np.arange(len(outcomes))
    width = 0.32

    bars1 = ax.bar(x - width/2, winners_means, width, yerr=winners_ci,
                   color='#2E6B4F', edgecolor='black', linewidth=0.5,
                   capsize=2, error_kw={'linewidth': 0.8, 'color': 'black'}, label='Winners (n=11)')
    bars2 = ax.bar(x + width/2, others_means, width, yerr=others_ci,
                   color='#A9A9A9', edgecolor='black', linewidth=0.5,
                   capsize=2, error_kw={'linewidth': 0.8, 'color': 'black'}, label='Others (n=66)')

    # Add significance stars
    for i, (label, p) in enumerate(zip(sig_labels, p_values)):
        max_height = max(winners_means[i] + winners_ci[i], others_means[i] + others_ci[i])
        ax.text(i, max_height + 0.1, label, ha='center', va='bottom', fontsize=8, fontweight='bold')

    ax.set_ylabel('Mean Score')
    ax.set_xticks(x)
    ax.set_xticklabels(outcomes, fontsize=6.5, linespacing=0.9)
    ax.set_ylim(1.5, 4.7)
    ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), frameon=True,
              edgecolor='black', fontsize=6.5, ncol=2)
    ax.grid(axis='y', linestyle=':', alpha=0.3, color='gray')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/figure5_winners_comparison.pdf',
                format='pdf', dpi=600, bbox_inches='tight')
    print("✓ Created figure5_winners_comparison.pdf")
    plt.close()


# ============================================================================
# OPTIONAL FIGURE 6: Predictors of Leeds CS Application (Horizontal Bars)
# ============================================================================
def create_figure6_predictors():
    """Shows correlation coefficients for top predictors of Leeds CS application"""

    predictors = [
        'AI understanding',
        'Hackathon\nfamiliarity',
        'CS courses\nknowledge',
        'Creative\nconfidence',
        'Group work\nsatisfaction'
    ]

    # Data from all_predictors_leeds_cs.csv
    correlations = [0.279, 0.236, 0.234, 0.211, 0.200]
    p_values = [0.014, 0.039, 0.040, 0.065, 0.081]
    significant = [True, True, True, False, False]

    # Color by significance
    colors = ['#2E6B4F' if sig else '#A9A9A9' for sig in significant]

    fig, ax = plt.subplots(figsize=(3.5, 2.5))

    y_pos = np.arange(len(predictors))
    bars = ax.barh(y_pos, correlations, color=colors, edgecolor='black', linewidth=0.5)

    # Add significance markers
    for i, (r, p, sig) in enumerate(zip(correlations, p_values, significant)):
        if sig:
            ax.text(r + 0.01, i, f'  * (p={p:.3f})', va='center', fontsize=6)
        else:
            ax.text(r + 0.01, i, f'  (p={p:.3f})', va='center', fontsize=6, color='0.5')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(predictors, fontsize=7)
    ax.set_xlabel('Spearman Correlation (r)')
    ax.set_xlim(0, 0.35)
    ax.grid(axis='x', linestyle=':', alpha=0.3, color='gray')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)

    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [Patch(facecolor='#2E6B4F', edgecolor='black', label='Significant (p<0.05)'),
                      Patch(facecolor='#A9A9A9', edgecolor='black', label='Not significant')]
    ax.legend(handles=legend_elements, loc='lower right', frameon=True,
             edgecolor='black', fontsize=6)

    plt.tight_layout()
    plt.savefig(f'{OUTPUT_DIR}/figure6_predictors.pdf',
                format='pdf', dpi=600, bbox_inches='tight')
    print("✓ Created figure6_predictors.pdf")
    plt.close()


# ============================================================================
# MAIN EXECUTION
# ============================================================================
if __name__ == '__main__':
    print("\n" + "="*70)
    print("GENERATING IEEE FIE 2026 CONFERENCE PAPER FIGURES")
    print("="*70 + "\n")

    print("Font settings:")
    print(f"  - Family: {matplotlib.rcParams['font.family']}")
    print(f"  - Serif fonts: {matplotlib.rcParams['font.serif']}")
    print(f"  - PDF fonttype: {matplotlib.rcParams['pdf.fonttype']} (Type 42 TrueType)")
    print(f"  - Output directory: {OUTPUT_DIR}/\n")

    create_figure1_school_distribution()
    create_figure2_session_satisfaction()
    create_figure3_learning_outcomes()
    create_figure4_application_likelihood()
    create_figure5_winners_comparison()
    create_figure6_predictors()

    print("\n" + "="*70)
    print("ALL FIGURES GENERATED SUCCESSFULLY")
    print("="*70)
    print("\nNext steps:")
    print("1. Verify figures with: ls -lh ../figures/")
    print("2. Check font embedding: pdffonts ../figures/figure1_school_distribution.pdf")
    print("3. Expected: All fonts should be Type 42 (TrueType) or Type 1")
    print("4. NO Type 3 fonts allowed (bitmap fonts - EDAS will reject)\n")
