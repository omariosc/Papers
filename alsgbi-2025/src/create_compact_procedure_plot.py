#!/usr/bin/env python3
"""
Compact Procedure Evidence Plot for ALSGBI 2025 Poster

Creates a very compact version of the procedure evidence plot 
suitable for limited poster space.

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

def create_compact_procedure_plot():
    """Create compact procedure evidence plot."""
    
    # Load procedure data
    data_dir = Path("data/plot_data")
    procedures_data = pd.read_csv(data_dir / "procedure_outcomes.csv")
    
    # Create very compact plot
    fig, ax = plt.subplots(figsize=(6, 3))  # Very compact: 6x3 inches
    
    # Extract data
    procedures = ['Appendectomy', 'Cholecystectomy', 'Thyroidectomy', 'Pilonidal', 'Ileoanal']
    study_counts = [5, 2, 1, 1, 1]
    patient_counts = [225000, 20000, 2031, 61, 785]
    
    # Color coding by evidence strength
    colors = ['#2E8B57', '#4682B4', '#DAA520', '#CD853F', '#CD853F']  # Strong, Moderate, Limited, Limited, Limited
    
    # Create horizontal bar chart (more space-efficient)
    y_pos = range(len(procedures))
    
    # Main bars showing number of studies
    bars = ax.barh(y_pos, study_counts, color=colors, alpha=0.8, edgecolor='black', linewidth=1)
    
    # Add patient count as text inside bars
    for i, (studies, patients, bar) in enumerate(zip(study_counts, patient_counts, bars)):
        # Format patient numbers compactly
        if patients >= 100000:
            patient_text = f'{patients/1000:.0f}K'
        elif patients >= 1000:
            patient_text = f'{patients/1000:.1f}K' 
        else:
            patient_text = str(patients)
        
        # Place text inside bar
        ax.text(studies/2, i, f'{studies} studies\n({patient_text} pts)', 
               ha='center', va='center', fontsize=9, fontweight='bold', color='white')
    
    # Formatting for compactness
    ax.set_yticks(y_pos)
    ax.set_yticklabels(procedures, fontsize=10, fontweight='bold')
    ax.set_xlabel('Number of Studies', fontsize=11, fontweight='bold')
    ax.set_title('Evidence Base by Procedure', fontsize=12, fontweight='bold', pad=10)
    
    # Tight limits
    ax.set_xlim(0, 6)
    
    # Remove top and right spines for cleaner look
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Minimal grid
    ax.grid(axis='x', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    # Add legend for evidence strength (compact)
    legend_elements = [
        plt.Rectangle((0,0),1,1, facecolor='#2E8B57', alpha=0.8, label='Strong (5+ studies)'),
        plt.Rectangle((0,0),1,1, facecolor='#4682B4', alpha=0.8, label='Moderate (2-4 studies)'),
        plt.Rectangle((0,0),1,1, facecolor='#DAA520', alpha=0.8, label='Limited (1 study)')
    ]
    
    ax.legend(handles=legend_elements, loc='lower right', fontsize=8, frameon=True, 
             fancybox=True, shadow=True, framealpha=0.9)
    
    plt.tight_layout()
    
    # Save the plot
    output_dir = Path("figures")
    plt.savefig(output_dir / "png" / "procedure_evidence_compact.png", dpi=300, bbox_inches='tight')
    plt.savefig(output_dir / "pdf" / "procedure_evidence_compact.pdf", bbox_inches='tight')
    plt.show()
    
    print("✅ Compact procedure evidence plot created successfully!")
    return True

def main():
    """Main execution function."""
    success = create_compact_procedure_plot()
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())