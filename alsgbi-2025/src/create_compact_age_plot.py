#!/usr/bin/env python3
"""
Compact Age-Stratified Plot for ALSGBI 2025

Creates a compact version of the age-stratified analysis showing only the odds ratios
with reduced vertical spacing.

Author: Claude AI Assistant  
Date: 2025-09-04
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Set style for publication-quality figures
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

def create_compact_age_plot():
    """Create compact age-stratified odds ratio plot."""
    
    # Load age effects data
    data_dir = Path("data/plot_data")
    age_data = pd.read_csv(data_dir / "age_effects_data.csv")
    
    # Create compact single plot
    fig, ax = plt.subplots(figsize=(10, 4))  # Reduced height from 6 to 4
    
    # Age effects data
    age_groups = age_data['age_group'].tolist()
    odds_ratios = age_data['odds_ratio'].tolist()
    ci_lower = age_data['ci_lower'].tolist()
    ci_upper = age_data['ci_upper'].tolist()
    colors = ['#FF6B6B', '#FFA06B', '#FFD93D']
    
    # Reduce vertical spacing by using smaller range
    y_pos = [0, 0.8, 1.6]  # Reduced from [0, 1, 2] to compress vertically
    
    # Horizontal forest plot style with compact spacing
    for i, (or_val, ci_l, ci_u, color, y) in enumerate(zip(odds_ratios, ci_lower, ci_upper, colors, y_pos)):
        ax.errorbar(or_val, y, xerr=[[or_val - ci_l], [ci_u - or_val]], 
                   fmt='o', color=color, markersize=12, capsize=5, linewidth=3)
        
        # Add odds ratio text next to each point
        ax.text(or_val + 0.3, y, f'{or_val:.2f}\n({ci_l:.2f}-{ci_u:.2f})', 
               ha='left', va='center', fontsize=11, fontweight='bold')
    
    # Vertical line at OR = 1
    ax.axvline(x=1, color='black', linestyle='--', alpha=0.7, linewidth=2)
    ax.text(1.02, 0.8, 'No Effect', rotation=90, ha='left', va='center', 
           fontsize=11, alpha=0.7, fontweight='bold')
    
    # Set y-axis with compact spacing
    ax.set_yticks(y_pos)
    ax.set_yticklabels(age_groups, fontsize=12, fontweight='bold')
    
    # Formatting
    ax.set_xlim(0.2, 2.5)
    ax.set_ylim(-0.3, 2.0)  # Reduced range for compactness
    ax.set_xlabel('Odds Ratio (95% CI)', fontsize=14, fontweight='bold')
    ax.set_title('Age-Stratified Analysis: PS vs GS Outcomes\n(Values <1 favor PS, >1 favor GS)', 
                fontsize=14, fontweight='bold')
    ax.grid(True, alpha=0.3, axis='x')
    ax.grid(False, axis='y')  # Remove horizontal grid for cleaner look
    
    # Add colored background regions
    ax.axvspan(0.2, 1, alpha=0.1, color='green', label='PS Better')
    ax.axvspan(1, 2.5, alpha=0.1, color='red', label='GS Better')
    
    # Add significance indicators
    p_values = age_data['p_value'].tolist()
    for i, (p_val, y) in enumerate(zip(p_values, y_pos)):
        if p_val == '<0.001' or (isinstance(p_val, (int, float)) and p_val < 0.001):
            ax.text(2.3, y, '***', ha='center', va='center', fontsize=14, fontweight='bold', color='red')
        elif isinstance(p_val, (int, float)) and p_val < 0.01:
            ax.text(2.3, y, '**', ha='center', va='center', fontsize=14, fontweight='bold', color='red')
        elif isinstance(p_val, (int, float)) and p_val < 0.05:
            ax.text(2.3, y, '*', ha='center', va='center', fontsize=14, fontweight='bold', color='red')
    
    # Add legend
    ax.legend(loc='upper right', frameon=True, fancybox=True, shadow=True)
    
    plt.tight_layout()
    
    # Save the plot
    output_dir = Path("figures")
    plt.savefig(output_dir / "png" / "age_stratified_compact.png", dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / "pdf" / "age_stratified_compact.pdf", bbox_inches='tight')
    plt.show()
    
    print("✅ Compact age-stratified plot created successfully!")
    return True

def main():
    """Main execution function."""
    success = create_compact_age_plot()
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())