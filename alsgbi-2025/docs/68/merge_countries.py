#!/usr/bin/env python3
"""
Merge robotic systems countries into laparoscopy data with continent mapping
"""

import pandas as pd
from pathlib import Path
from country_continent_mapping import get_continent

def load_existing_data():
    """Load existing laparoscopy data"""
    lap_file = Path("laparoscopy_by_continent.csv")
    df = pd.read_csv(lap_file)
    return df

def load_robotic_countries():
    """Load countries from robotic systems file"""
    robotic_file = Path("robotic_systems_by_country.csv") 
    df = pd.read_csv(robotic_file)
    return df['Country'].tolist()

def create_comprehensive_dataset():
    """Create comprehensive dataset with all countries"""
    
    # Load existing data
    existing_df = load_existing_data()
    existing_countries = set(existing_df['Country'].tolist())
    
    # Load all countries from robotic file
    all_countries = load_robotic_countries()
    
    print(f"Existing countries in laparoscopy data: {len(existing_countries)}")
    print(f"Total countries in robotic data: {len(all_countries)}")
    
    # Find missing countries
    missing_countries = [country for country in all_countries 
                        if country not in existing_countries]
    
    print(f"Missing countries to add: {len(missing_countries)}")
    
    # Create rows for missing countries
    new_rows = []
    for country in missing_countries:
        continent = get_continent(country)
        new_row = {
            'Continent': continent,
            'Country': country,
            'Year': -1,
            'Laparoscopic Procedures (annual)': -1,
            'Laparoscopic Procedures (% of all surgeries)': -1,
            'Trained Laparoscopic Surgeons': -1,
            'Population': -1,
            'Lap. Surgeons per 100k': -1
        }
        new_rows.append(new_row)
    
    # Create DataFrame for new rows
    new_df = pd.DataFrame(new_rows)
    
    # Combine with existing data
    comprehensive_df = pd.concat([existing_df, new_df], ignore_index=True)
    
    # Sort by continent and country
    comprehensive_df = comprehensive_df.sort_values(['Continent', 'Country'])
    
    print(f"Total countries in comprehensive dataset: {len(comprehensive_df)}")
    
    # Add additional columns for data collection
    comprehensive_df['Source'] = ''
    comprehensive_df['Source_URL'] = ''
    comprehensive_df['Notes'] = ''
    comprehensive_df['Data_Collection_Status'] = 'pending'
    comprehensive_df['Last_Updated'] = ''
    
    return comprehensive_df

def save_comprehensive_dataset(df):
    """Save the comprehensive dataset"""
    output_file = Path("updated_laparoscopy_by_continent.csv")
    df.to_csv(output_file, index=False)
    print(f"Saved comprehensive dataset to: {output_file}")
    
    # Print summary by continent
    print("\nSummary by continent:")
    continent_summary = df['Continent'].value_counts().sort_index()
    for continent, count in continent_summary.items():
        print(f"  {continent}: {count} countries")

if __name__ == "__main__":
    comprehensive_df = create_comprehensive_dataset()
    save_comprehensive_dataset(comprehensive_df)
    
    # Show some examples of new entries
    print("\nSample of newly added countries:")
    mask = comprehensive_df['Year'] == -1
    sample_new = comprehensive_df[mask].head(10)[['Continent', 'Country']]
    print(sample_new.to_string(index=False))