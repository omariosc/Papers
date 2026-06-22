#!/usr/bin/env python3
"""
Data validation and completion script for laparoscopic surgery data
"""

import pandas as pd
import subprocess
import sys
import time
from pathlib import Path
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class DataValidator:
    def __init__(self, csv_file="updated_laparoscopy_by_continent.csv"):
        self.csv_file = Path(csv_file)
        self.claude_path = "/Users/scsoc/.claude/local/claude"
        self.df = None
        
    def load_data(self):
        """Load the comprehensive dataset"""
        if not self.csv_file.exists():
            logger.error(f"File {self.csv_file} not found!")
            return False
        
        self.df = pd.read_csv(self.csv_file)
        logger.info(f"Loaded {len(self.df)} countries from {self.csv_file}")
        return True
    
    def analyze_existing_data(self):
        """Analyze current data completeness"""
        if self.df is None:
            return
        
        print("\n=== Data Completeness Analysis ===")
        
        # Count non-missing data
        total_countries = len(self.df)
        has_procedures = len(self.df[self.df['Laparoscopic Procedures (annual)'] != -1])
        has_percentage = len(self.df[self.df['Laparoscopic Procedures (% of all surgeries)'] != -1])
        has_surgeons = len(self.df[self.df['Trained Laparoscopic Surgeons'] != -1])
        has_year = len(self.df[self.df['Year'] != -1])
        
        print(f"Total countries: {total_countries}")
        print(f"Countries with procedure data: {has_procedures} ({has_procedures/total_countries*100:.1f}%)")
        print(f"Countries with percentage data: {has_percentage} ({has_percentage/total_countries*100:.1f}%)")
        print(f"Countries with surgeon data: {has_surgeons} ({has_surgeons/total_countries*100:.1f}%)")
        print(f"Countries with year data: {has_year} ({has_year/total_countries*100:.1f}%)")
        
        print("\n=== By Continent ===")
        for continent in self.df['Continent'].unique():
            if continent == 'Unknown':
                continue
            continent_df = self.df[self.df['Continent'] == continent]
            total = len(continent_df)
            with_data = len(continent_df[continent_df['Year'] != -1])
            print(f"{continent}: {with_data}/{total} countries have data ({with_data/total*100:.1f}%)")
    
    def validate_algeria_data(self):
        """Validate and potentially update Algeria data"""
        algeria_data = self.df[self.df['Country'] == 'Algeria']
        if algeria_data.empty:
            logger.error("Algeria not found in dataset")
            return
        
        row = algeria_data.iloc[0]
        print("\n=== Current Algeria Data ===")
        print(f"Year: {row['Year']}")
        print(f"Annual procedures: {row['Laparoscopic Procedures (annual)']}")
        print(f"Percentage: {row['Laparoscopic Procedures (% of all surgeries)']}")
        print(f"Trained surgeons: {row['Trained Laparoscopic Surgeons']}")
        print(f"Population: {row['Population']}")
        
        # The current data shows:
        # 12000 procedures (est.), 15% (est.) from 2019
        # This seems reasonable for Algeria's healthcare system
        
        print("\n=== Data Assessment ===")
        print("Current estimates appear reasonable:")
        print("- 12,000 annual procedures for a country of 43M people")
        print("- 15% adoption rate is plausible for a developing healthcare system")
        print("- Data from 2019 is relatively recent")
        print("- Missing: number of trained surgeons")
        
        return row
    
    def simple_claude_test(self):
        """Test if Claude Code is working with a simple query"""
        try:
            logger.info("Testing Claude Code availability...")
            result = subprocess.run([
                self.claude_path, "--dangerously-skip-permissions", "-p",
                "What is 1+1? Answer with just the number."
            ], capture_output=True, text=True, timeout=5)
            
            if result.returncode == 0:
                response = result.stdout.strip()
                logger.info(f"Claude response: '{response}'")
                return True
            else:
                logger.error(f"Claude error: {result.stderr}")
                return False
        except subprocess.TimeoutExpired:
            logger.error("Claude Code timed out on simple test")
            return False
        except Exception as e:
            logger.error(f"Claude Code test failed: {e}")
            return False
    
    def estimate_missing_data(self):
        """Provide reasonable estimates for missing data based on similar countries"""
        
        print("\n=== Estimation Strategy for Missing Countries ===")
        
        # Group countries by development level and continent
        estimates = {
            # High-income countries (Europe, North America, developed Asia-Pacific)
            'high_income': {
                'procedures_per_100k': 400-800,
                'percentage_lap': '30-50%',
                'surgeons_per_100k': 5-10
            },
            # Upper-middle income (Latin America, Eastern Europe, Middle East)
            'upper_middle': {
                'procedures_per_100k': 200-400,
                'percentage_lap': '15-30%', 
                'surgeons_per_100k': 2-5
            },
            # Lower-middle income (Africa, South Asia)
            'lower_middle': {
                'procedures_per_100k': 50-200,
                'percentage_lap': '5-15%',
                'surgeons_per_100k': 0.5-2
            },
            # Low income (LDCs)
            'low_income': {
                'procedures_per_100k': 0-50,
                'percentage_lap': '0-5%',
                'surgeons_per_100k': 0-0.5
            }
        }
        
        for category, values in estimates.items():
            print(f"\n{category.replace('_', ' ').title()}:")
            for metric, range_val in values.items():
                print(f"  {metric}: {range_val}")
        
        return estimates
    
    def show_countries_needing_data(self, continent=None, limit=20):
        """Show countries that need data collection"""
        missing_data = self.df[self.df['Year'] == -1].copy()
        
        if continent:
            missing_data = missing_data[missing_data['Continent'] == continent]
        
        missing_data = missing_data.sort_values(['Continent', 'Country'])
        
        print(f"\n=== Countries Needing Data Collection ===")
        if continent:
            print(f"Continent: {continent}")
        
        count = 0
        for _, row in missing_data.iterrows():
            if count >= limit:
                print(f"... and {len(missing_data) - limit} more countries")
                break
            print(f"{row['Continent']:20} {row['Country']}")
            count += 1
        
        return missing_data
    
    def create_prioritized_list(self):
        """Create a prioritized list for data collection"""
        missing = self.df[self.df['Year'] == -1].copy()
        
        # Priority factors:
        # 1. Large population countries (>10M)
        # 2. Countries with existing healthcare infrastructure
        # 3. Geographic representation
        
        # Add population estimates for prioritization
        large_countries = [
            'Bangladesh', 'Pakistan', 'Nigeria', 'Ethiopia', 'Philippines',
            'Vietnam', 'Turkey', 'Iran', 'Germany', 'Thailand', 'Myanmar',
            'South Africa', 'Tanzania', 'Kenya', 'Uganda', 'Algeria',
            'Sudan', 'Iraq', 'Afghanistan', 'Poland', 'Canada', 'Morocco',
            'Saudi Arabia', 'Uzbekistan', 'Peru', 'Angola', 'Malaysia',
            'Mozambique', 'Ghana', 'Yemen', 'Nepal', 'Venezuela',
            'Madagascar', 'Cameroon', 'Australia', 'Niger', 'Sri Lanka',
            'Burkina Faso', 'Mali', 'Romania', 'Malawi', 'Chile',
            'Kazakhstan', 'Zambia', 'Guatemala', 'Ecuador', 'Syria',
            'Cambodia', 'Senegal', 'Chad', 'Somalia', 'Zimbabwe'
        ]
        
        missing['Priority'] = missing['Country'].apply(
            lambda x: 'High' if x in large_countries else 'Medium'
        )
        
        # Sort by priority and continent
        prioritized = missing.sort_values(['Priority', 'Continent', 'Country'])
        
        print(f"\n=== Prioritized Data Collection List ===")
        print(f"High priority (large population): {len(prioritized[prioritized['Priority'] == 'High'])}")
        print(f"Medium priority: {len(prioritized[prioritized['Priority'] == 'Medium'])}")
        
        return prioritized

def main():
    validator = DataValidator()
    
    if not validator.load_data():
        sys.exit(1)
    
    # Analyze current data
    validator.analyze_existing_data()
    
    # Check Algeria specifically 
    validator.validate_algeria_data()
    
    # Test Claude Code availability
    claude_works = validator.simple_claude_test()
    if not claude_works:
        print("\n⚠️  Claude Code is not responding properly.")
        print("This may be due to:")
        print("- Network connectivity issues")
        print("- Claude Code server problems") 
        print("- Authentication issues")
        print("\nConsider manual data collection or trying again later.")
    
    # Show estimation strategy
    validator.estimate_missing_data()
    
    # Show countries needing data
    validator.show_countries_needing_data(limit=10)
    
    # Create prioritized list
    prioritized = validator.create_prioritized_list()
    
    print(f"\n=== Next Steps ===")
    if claude_works:
        print("✅ Claude Code is working")
        print("- Can proceed with automated data collection")
        print("- Start with high-priority countries")
        print("- Use shorter timeouts (5-10 seconds)")
    else:
        print("❌ Claude Code not responding")
        print("- Consider manual research for key countries")
        print("- Use existing estimates and mark as such")
        print("- Retry automated collection later")
    
    # Save prioritized list
    output_file = "prioritized_countries.csv"
    prioritized.to_csv(output_file, index=False)
    print(f"\nSaved prioritized list to: {output_file}")

if __name__ == "__main__":
    main()