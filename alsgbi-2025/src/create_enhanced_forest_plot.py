#!/usr/bin/env python3
"""
Enhanced Forest Plot for ALSGBI 2025

Creates an improved forest plot with clear shading and labeling
to show which surgeon type is favored.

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

def create_enhanced_forest_plot():
    """Create enhanced forest plot with shading and clear labels."""
    
    # Load data
    data_dir = Path("data/plot_data")
    meta_data = pd.read_csv(data_dir / "meta_analysis_results.csv")
    individual_data = pd.read_csv(data_dir / "individual_study_results.csv")
    
    # Create forest plot
    fig, axes = plt.subplots(3, 1, figsize=(14, 12))
    
    outcomes = ['Negative Appendectomy', 'Overall Complications', '30-Day Readmission']
    colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
    
    # Define interpretation for each outcome (what RR >1 means)
    outcome_interpretations = {
        'Negative Appendectomy': {'>1': 'GS Higher Rate', '<1': 'PS Higher Rate'},
        'Overall Complications': {'>1': 'GS Higher Rate', '<1': 'PS Higher Rate'}, 
        '30-Day Readmission': {'>1': 'GS Higher Rate', '<1': 'PS Higher Rate'}
    }
    
    for idx, outcome in enumerate(outcomes):
        ax = axes[idx]
        
        # Get data for this outcome
        meta_result = meta_data[meta_data['outcome'] == outcome].iloc[0]
        studies = individual_data[individual_data['outcome'] == outcome]
        
        # Add shaded regions
        ax.axvspan(0.3, 1.0, alpha=0.15, color='blue', label=outcome_interpretations[outcome]['<1'])
        ax.axvspan(1.0, 3.0, alpha=0.15, color='red', label=outcome_interpretations[outcome]['>1'])
        
        # Plot individual studies
        y_positions = range(len(studies))
        study_names = studies['study'].tolist()
        rrs = studies['rr'].tolist()
        ci_lowers = studies['ci_lower'].tolist()
        ci_uppers = studies['ci_upper'].tolist()
        weights = studies['weight'].tolist() if 'weight' in studies.columns else [20] * len(studies)
        
        for i, (study, rr, ci_l, ci_u, weight) in enumerate(zip(study_names, rrs, ci_lowers, ci_uppers, weights)):
            # Error bars
            ax.errorbar(rr, i, 
                       xerr=[[rr - ci_l], [ci_u - rr]], 
                       fmt='s', color='gray', alpha=0.8, capsize=4, 
                       markersize=8, linewidth=2)
            
            # Study labels on left
            ax.text(-0.05, i, study, ha='right', va='center', 
                   fontsize=11, fontweight='bold', 
                   transform=ax.get_yaxis_transform())
            
            # Effect size and CI on right
            ax.text(1.05, i, f'{rr:.2f} ({ci_l:.2f}-{ci_u:.2f})', 
                   ha='left', va='center', fontsize=10,
                   transform=ax.get_yaxis_transform())
        
        # Pooled estimate (diamond)
        pooled_rr = meta_result['rr']
        pooled_ci_l = meta_result['ci_lower'] 
        pooled_ci_u = meta_result['ci_upper']
        
        diamond_y = len(studies) + 0.5
        diamond_x = [pooled_ci_l, pooled_rr, pooled_ci_u, pooled_rr]
        diamond_y_coords = [diamond_y, diamond_y + 0.2, diamond_y, diamond_y - 0.2]
        
        ax.fill(diamond_x, diamond_y_coords, color=colors[idx], alpha=0.9, 
               edgecolor='black', linewidth=2, zorder=10)
        
        # Pooled estimate label
        ax.text(-0.05, diamond_y, 'Pooled', ha='right', va='center', 
               fontsize=12, fontweight='bold',
               transform=ax.get_yaxis_transform())
        
        # Pooled effect size
        ax.text(1.05, diamond_y, f'{pooled_rr:.2f} ({pooled_ci_l:.2f}-{pooled_ci_u:.2f})', 
               ha='left', va='center', fontsize=11, fontweight='bold',
               transform=ax.get_yaxis_transform())
        
        # Vertical line at RR = 1 (no effect)
        ax.axvline(x=1, color='black', linestyle='--', alpha=0.8, linewidth=2, zorder=5)
        
        # Add "No Effect" label centered on the line
        ax.text(1.02, (len(studies) + 0.5) / 2, 'No Effect', rotation=90, ha='left', va='center', 
               fontsize=10, alpha=0.7, fontweight='bold')
        
        # Formatting
        ax.set_xlim(0.3, 3.0)
        ax.set_ylim(-0.5, len(studies) + 1.2)
        ax.set_xlabel('Risk Ratio (95% CI)', fontsize=13, fontweight='bold')
        
        # Title with key statistics
        p_val = meta_result['p_value']
        i_squared = meta_result['i_squared']
        title = f'{outcome}\nPooled RR: {pooled_rr:.2f} (95% CI: {pooled_ci_l:.2f}-{pooled_ci_u:.2f}), p={p_val}, I²={i_squared}%'
        ax.set_title(title, fontweight='bold', fontsize=12, pad=15)
        
        # Add outcome-specific labels in top corners with padding
        ax.text(0.02, 0.92, outcome_interpretations[outcome]['<1'], 
               transform=ax.transAxes, ha='left', va='top', 
               fontsize=10, fontweight='bold', color='blue',
               bbox=dict(boxstyle="round,pad=0.3", facecolor="lightblue", alpha=0.7))
        
        ax.text(0.98, 0.92, outcome_interpretations[outcome]['>1'], 
               transform=ax.transAxes, ha='right', va='top', 
               fontsize=10, fontweight='bold', color='red',
               bbox=dict(boxstyle="round,pad=0.3", facecolor="lightcoral", alpha=0.7))
        
        # Remove y-axis ticks and labels
        ax.set_yticks([])
        ax.grid(True, alpha=0.3, axis='x')
        ax.grid(False, axis='y')
        
        # Add weight column header if this is the first plot
        if idx == 0:
            ax.text(1.05, len(studies) + 1, 'RR (95% CI)', ha='left', va='center', 
                   fontsize=11, fontweight='bold', style='italic',
                   transform=ax.get_yaxis_transform())
    
    plt.tight_layout()
    
    # Save the plot
    output_dir = Path("figures")
    plt.savefig(output_dir / "png" / "forest_plot_enhanced.png", dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / "pdf" / "forest_plot_enhanced.pdf", bbox_inches='tight')
    plt.show()
    
    print("✅ Enhanced forest plot created successfully!")
    return True

def main():
    """Main execution function."""
    success = create_enhanced_forest_plot()
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())