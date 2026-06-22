"""
Generate comprehensive satisfaction comparison for ALL schools
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Configuration
INPUT_FILE = Path("feedback_results/data/cleaned_feedback.csv")
OUTPUT_DIR = Path("feedback_results/plots/comparisons")
TABLES_DIR = Path("feedback_results/tables")

# Load data
df = pd.read_csv(INPUT_FILE)

# Encode satisfaction
SATISFACTION_SCALE = {'Fully': 3, 'Partly': 2, 'Not really': 1}
if 'Overall' in df.columns:
    df['Overall_encoded'] = df['Overall'].map(SATISFACTION_SCALE)

# Calculate satisfaction metrics by school
school_satisfaction = df.groupby('Name of school/ college').agg({
    'Overall': lambda x: (x == 'Fully').sum(),
    'Overall_encoded': ['mean', 'std', 'count']
}).reset_index()

school_satisfaction.columns = ['School', 'Fully_Count', 'Mean_Score', 'Std_Dev', 'n']

# Calculate percentages
school_satisfaction['Fully_Pct'] = (school_satisfaction['Fully_Count'] / school_satisfaction['n'] * 100).round(1)
school_satisfaction['Partly_Count'] = df.groupby('Name of school/ college')['Overall'].apply(lambda x: (x == 'Partly').sum()).values
school_satisfaction['Partly_Pct'] = (school_satisfaction['Partly_Count'] / school_satisfaction['n'] * 100).round(1)
school_satisfaction['Not_Really_Count'] = df.groupby('Name of school/ college')['Overall'].apply(lambda x: (x == 'Not really').sum()).values
school_satisfaction['Not_Really_Pct'] = (school_satisfaction['Not_Really_Count'] / school_satisfaction['n'] * 100).round(1)

# Round scores
school_satisfaction['Mean_Score'] = school_satisfaction['Mean_Score'].round(3)
school_satisfaction['Std_Dev'] = school_satisfaction['Std_Dev'].round(3)

# Sort by mean score descending
school_satisfaction = school_satisfaction.sort_values('Mean_Score', ascending=False)

# Save detailed table
school_satisfaction.to_csv(TABLES_DIR / 'all_schools_satisfaction_detailed.csv', index=False)

# Print table
print("=" * 100)
print("SATISFACTION COMPARISON - ALL SCHOOLS")
print("=" * 100)
print()
print(f"{'School':<50} {'n':<4} {'Mean':<6} {'Fully %':<8} {'Partly %':<9} {'Not Really %'}")
print("-" * 100)

for _, row in school_satisfaction.iterrows():
    print(f"{row['School']:<50} {int(row['n']):<4} {row['Mean_Score']:<6.3f} {row['Fully_Pct']:<8.1f} {row['Partly_Pct']:<9.1f} {row['Not_Really_Pct']:.1f}")

print("-" * 100)
print(f"{'OVERALL':<50} {int(school_satisfaction['n'].sum()):<4} {df['Overall_encoded'].mean():<6.3f} {(df['Overall'] == 'Fully').sum() / len(df) * 100:<8.1f} {(df['Overall'] == 'Partly').sum() / len(df) * 100:<9.1f} {(df['Overall'] == 'Not really').sum() / len(df) * 100:.1f}")
print()

# Create visualization - ALL schools
fig, ax = plt.subplots(figsize=(14, 10))

# Sort for visualization
school_satisfaction_viz = school_satisfaction.sort_values('Mean_Score', ascending=True)

# Create horizontal bar chart
y_pos = np.arange(len(school_satisfaction_viz))
bars = ax.barh(y_pos, school_satisfaction_viz['Mean_Score'], color='steelblue', alpha=0.8)

# Color bars by performance
colors = []
for score in school_satisfaction_viz['Mean_Score']:
    if score >= 2.8:
        colors.append('#2ecc71')  # Green for high
    elif score >= 2.5:
        colors.append('#3498db')  # Blue for medium
    else:
        colors.append('#e67e22')  # Orange for lower

for bar, color in zip(bars, colors):
    bar.set_color(color)

# Customize
ax.set_yticks(y_pos)
ax.set_yticklabels(school_satisfaction_viz['School'], fontsize=9)
ax.set_xlabel('Mean Satisfaction Score (1-3)', fontsize=12, fontweight='bold')
ax.set_title('Overall Satisfaction by School - ALL SCHOOLS', fontsize=14, fontweight='bold', pad=20)
ax.set_xlim(0, 3.0)

# Add overall mean line
overall_mean = df['Overall_encoded'].mean()
ax.axvline(overall_mean, color='red', linestyle='--', linewidth=2, label=f'Overall Mean: {overall_mean:.2f}', alpha=0.7)

# Add value labels with sample size
for i, (idx, row) in enumerate(school_satisfaction_viz.iterrows()):
    score = row['Mean_Score']
    n = int(row['n'])
    ax.text(score + 0.05, i, f'{score:.2f} (n={n})', va='center', fontsize=8, fontweight='bold')

ax.legend(fontsize=10)
ax.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'all_schools_satisfaction_comparison.png', dpi=300, bbox_inches='tight')
print(f"✓ Visualization saved to {OUTPUT_DIR / 'all_schools_satisfaction_comparison.png'}")

# Create stacked bar chart showing distribution
fig, ax = plt.subplots(figsize=(14, 10))

school_satisfaction_viz = school_satisfaction.sort_values('Fully_Pct', ascending=True)
y_pos = np.arange(len(school_satisfaction_viz))

# Create stacked bars
p1 = ax.barh(y_pos, school_satisfaction_viz['Fully_Pct'], color='#2ecc71', label='Fully')
p2 = ax.barh(y_pos, school_satisfaction_viz['Partly_Pct'], left=school_satisfaction_viz['Fully_Pct'], color='#f39c12', label='Partly')
p3 = ax.barh(y_pos, school_satisfaction_viz['Not_Really_Pct'],
             left=school_satisfaction_viz['Fully_Pct'] + school_satisfaction_viz['Partly_Pct'],
             color='#e74c3c', label='Not really')

ax.set_yticks(y_pos)
ax.set_yticklabels(school_satisfaction_viz['School'], fontsize=9)
ax.set_xlabel('Percentage (%)', fontsize=12, fontweight='bold')
ax.set_title('Satisfaction Distribution by School - ALL SCHOOLS', fontsize=14, fontweight='bold', pad=20)
ax.set_xlim(0, 100)

# Add sample size to labels
for i, (idx, row) in enumerate(school_satisfaction_viz.iterrows()):
    n = int(row['n'])
    ax.text(102, i, f'n={n}', va='center', fontsize=8)

ax.legend(loc='lower right', fontsize=10)
ax.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / 'all_schools_satisfaction_distribution.png', dpi=300, bbox_inches='tight')
print(f"✓ Distribution chart saved to {OUTPUT_DIR / 'all_schools_satisfaction_distribution.png'}")

# Create markdown report
report = []
report.append("# Satisfaction Comparison - ALL SCHOOLS\n\n")
report.append(f"**Generated**: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
report.append("## Summary Statistics\n\n")
report.append(f"- **Total schools**: {len(school_satisfaction)}\n")
report.append(f"- **Overall mean satisfaction**: {df['Overall_encoded'].mean():.3f}/3.0\n")
report.append(f"- **Highest scoring school**: {school_satisfaction.iloc[0]['School']} ({school_satisfaction.iloc[0]['Mean_Score']:.3f})\n")
report.append(f"- **Lowest scoring school**: {school_satisfaction.iloc[-1]['School']} ({school_satisfaction.iloc[-1]['Mean_Score']:.3f})\n\n")

report.append("## Detailed Breakdown by School\n\n")
report.append("| Rank | School | n | Mean Score | Fully % | Partly % | Not Really % |\n")
report.append("|------|--------|---|------------|---------|----------|-------------|\n")

for rank, (_, row) in enumerate(school_satisfaction.iterrows(), 1):
    report.append(f"| {rank} | {row['School']} | {int(row['n'])} | {row['Mean_Score']:.3f} | {row['Fully_Pct']:.1f}% | {row['Partly_Pct']:.1f}% | {row['Not_Really_Pct']:.1f}% |\n")

report.append("\n## Performance Categories\n\n")

# Categorize schools
high_performers = school_satisfaction[school_satisfaction['Mean_Score'] >= 2.8]
medium_performers = school_satisfaction[(school_satisfaction['Mean_Score'] >= 2.5) & (school_satisfaction['Mean_Score'] < 2.8)]
lower_performers = school_satisfaction[school_satisfaction['Mean_Score'] < 2.5]

report.append(f"### High Performers (≥2.8/3.0)\n")
report.append(f"**{len(high_performers)} schools**\n\n")
for _, row in high_performers.iterrows():
    report.append(f"- **{row['School']}**: {row['Mean_Score']:.3f} (n={int(row['n'])}, {row['Fully_Pct']:.1f}% Fully)\n")

report.append(f"\n### Medium Performers (2.5-2.79/3.0)\n")
report.append(f"**{len(medium_performers)} schools**\n\n")
for _, row in medium_performers.iterrows():
    report.append(f"- **{row['School']}**: {row['Mean_Score']:.3f} (n={int(row['n'])}, {row['Fully_Pct']:.1f}% Fully)\n")

report.append(f"\n### Lower Performers (<2.5/3.0)\n")
report.append(f"**{len(lower_performers)} schools**\n\n")
for _, row in lower_performers.iterrows():
    report.append(f"- **{row['School']}**: {row['Mean_Score']:.3f} (n={int(row['n'])}, {row['Fully_Pct']:.1f}% Fully)\n")

report.append("\n## Notes\n\n")
report.append("- Sample sizes vary considerably (n=1 to n=26)\n")
report.append("- Schools with smaller sample sizes (n<5) should be interpreted with caution\n")
report.append("- Overall satisfaction mean: 2.62/3.0 (63.6% Fully, 35.1% Partly, 1.3% Not really)\n")

# Save report
with open(Path("feedback_results/reports/all_schools_satisfaction_comparison.md"), 'w') as f:
    f.writelines(report)

print(f"✓ Report saved to feedback_results/reports/all_schools_satisfaction_comparison.md")
print()
print("=" * 100)
print("ANALYSIS COMPLETE!")
print("=" * 100)
