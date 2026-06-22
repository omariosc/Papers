#!/usr/bin/env python3
"""
Automated laparoscopic surgery data collection using Claude Code
"""

import pandas as pd
import subprocess
import sys
import time
import re
from pathlib import Path
from datetime import datetime
import argparse
import json
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('data_collection.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class LaparoscopyDataCollector:
    def __init__(self, csv_file="updated_laparoscopy_by_continent.csv"):
        self.csv_file = Path(csv_file)
        self.claude_path = "/Users/scsoc/.claude/local/claude"
        self.timeout = 30  # seconds
        self.df = None
        self.progress_file = Path("collection_progress.json")
        
    def load_data(self):
        """Load the comprehensive dataset"""
        if not self.csv_file.exists():
            logger.error(f"File {self.csv_file} not found!")
            return False
        
        self.df = pd.read_csv(self.csv_file)
        logger.info(f"Loaded {len(self.df)} countries from {self.csv_file}")
        return True
    
    def save_progress(self, country, status, data=None):
        """Save progress to file for resumability"""
        progress = {}
        if self.progress_file.exists():
            with open(self.progress_file, 'r') as f:
                progress = json.load(f)
        
        progress[country] = {
            'status': status,
            'timestamp': datetime.now().isoformat(),
            'data': data
        }
        
        with open(self.progress_file, 'w') as f:
            json.dump(progress, f, indent=2)
    
    def get_search_prompts(self, country):
        """Generate comprehensive search prompts for a country"""
        prompts = [
            f"""Find laparoscopic surgery data for {country}:

1. Annual laparoscopic procedures performed
2. Percentage of surgeries that are laparoscopic  
3. Number of trained laparoscopic surgeons
4. Most recent year of data

Search medical journals, health ministry reports, WHO data. Provide specific numbers with sources if available, or reasonable estimates marked clearly as estimates.""",

            f"""Find additional laparoscopic surgery data for {country}:

Search for:
- Healthcare infrastructure related to minimally invasive surgery
- Training programs for laparoscopic techniques
- Major hospitals offering laparoscopic procedures
- Medical equipment availability (trocars, cameras, insufflators)
- Surgical volume trends over recent years
- Any barriers to laparoscopic surgery adoption

Look for data from:
- National surgical registries
- Medical device companies' market reports
- Academic medical centers
- Surgical training institutions
- Healthcare policy documents""",

            f"""Search for contextual healthcare data for {country}:

Find:
- Total annual surgical procedures (for percentage calculations)
- Surgeon workforce statistics
- Healthcare spending on surgical equipment
- Medical education capacity
- Regional/urban vs rural healthcare disparities in surgical care

Sources to check:
- World Bank health data
- OECD health statistics (if applicable)
- Regional medical associations
- Healthcare economics publications
- Government health expenditure reports"""
        ]
        
        return prompts
    
    def run_claude_search(self, country, prompt):
        """Run Claude Code search for specific country and prompt"""
        try:
            logger.info(f"Searching for {country}...")
            
            # Create a shell command using echo and pipe
            # Escape quotes in the prompt
            escaped_prompt = prompt.replace('"', '\\"').replace('$', '\\$')
            shell_cmd = f'echo "{escaped_prompt}" | {self.claude_path} --dangerously-skip-permissions -p'
            
            result = subprocess.run(
                shell_cmd,
                shell=True,
                capture_output=True,
                text=True,
                timeout=self.timeout
            )
            
            if result.returncode == 0:
                return result.stdout.strip()
            else:
                logger.warning(f"Claude search failed for {country}: {result.stderr}")
                return None
                
        except subprocess.TimeoutExpired:
            logger.warning(f"Timeout for {country} search")
            return None
        except Exception as e:
            logger.error(f"Error searching for {country}: {e}")
            return None
    
    def extract_data_from_response(self, response_text, country):
        """Extract structured data from Claude's response"""
        if not response_text:
            return None
        
        # Initialize data structure
        extracted_data = {
            'annual_procedures': None,
            'percentage_lap': None,
            'trained_surgeons': None,
            'population': None,
            'year': None,
            'source': None,
            'notes': response_text[:500] + "..." if len(response_text) > 500 else response_text
        }
        
        # Try to extract numerical data using regex patterns
        patterns = {
            'annual_procedures': [
                r'(\d{1,3}(?:,\d{3})*(?:\.\d+)?)\s*(?:thousand|k)\s*(?:laparoscopic|lap\.?|procedures)',
                r'(\d{1,3}(?:,\d{3})*(?:\.\d+)?)\s*(?:laparoscopic|lap\.?|procedures)',
                r'(\d+(?:,\d+)*)\s*(?:annual|yearly).*(?:laparoscopic|procedures)'
            ],
            'percentage_lap': [
                r'(\d+(?:\.\d+)?)\s*%.*(?:laparoscopic|minimally invasive)',
                r'(\d+(?:\.\d+)?)\s*percent.*(?:laparoscopic|lap\.?)'
            ],
            'trained_surgeons': [
                r'(\d+(?:,\d+)*)\s*(?:trained|certified).*(?:surgeons|laparoscopic)',
                r'(\d+(?:,\d+)*)\s*surgeons.*(?:trained|laparoscopic)'
            ],
            'year': [
                r'(?:20\d{2})',  # Years from 2000-2099
                r'(\d{4})'  # Any 4-digit number (likely a year)
            ]
        }
        
        for field, regex_list in patterns.items():
            for pattern in regex_list:
                match = re.search(pattern, response_text, re.IGNORECASE)
                if match:
                    value = match.group(1) if match.groups() else match.group(0)
                    extracted_data[field] = value
                    break
        
        return extracted_data
    
    def collect_country_data(self, country):
        """Collect all available data for a specific country"""
        logger.info(f"Starting data collection for {country}")
        
        prompts = self.get_search_prompts(country)
        all_responses = []
        
        for i, prompt in enumerate(prompts, 1):
            logger.info(f"Running search {i}/{len(prompts)} for {country}")
            response = self.run_claude_search(country, prompt)
            if response:
                all_responses.append(response)
            
            # Brief pause between searches
            time.sleep(2)
        
        if not all_responses:
            logger.warning(f"No data collected for {country}")
            self.save_progress(country, "failed")
            return None
        
        # Combine all responses for analysis
        combined_response = "\n\n".join(all_responses)
        extracted_data = self.extract_data_from_response(combined_response, country)
        
        if extracted_data:
            self.save_progress(country, "completed", extracted_data)
            logger.info(f"Successfully collected data for {country}")
        else:
            self.save_progress(country, "partial", {"raw_response": combined_response[:1000]})
            logger.warning(f"Partial data collection for {country}")
        
        return extracted_data
    
    def update_dataset(self, country, data):
        """Update the CSV file with collected data"""
        if not data or not self.df is not None:
            return False
        
        # Find the country row
        mask = self.df['Country'] == country
        if not mask.any():
            logger.warning(f"Country {country} not found in dataset")
            return False
        
        # Update fields if data is available
        updates = {}
        if data.get('annual_procedures'):
            updates['Laparoscopic Procedures (annual)'] = data['annual_procedures']
        if data.get('percentage_lap'):
            updates['Laparoscopic Procedures (% of all surgeries)'] = f"{data['percentage_lap']}%"
        if data.get('trained_surgeons'):
            updates['Trained Laparoscopic Surgeons'] = data['trained_surgeons']
        if data.get('year'):
            updates['Year'] = data['year']
        if data.get('source'):
            updates['Source'] = data['source']
        if data.get('notes'):
            updates['Notes'] = data['notes']
        
        updates['Data_Collection_Status'] = 'completed'
        updates['Last_Updated'] = datetime.now().strftime('%Y-%m-%d')
        
        # Apply updates
        for field, value in updates.items():
            self.df.loc[mask, field] = value
        
        logger.info(f"Updated {len(updates)} fields for {country}")
        return True
    
    def save_updated_dataset(self):
        """Save the updated dataset"""
        if self.df is not None:
            backup_file = f"updated_laparoscopy_by_continent_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            self.df.to_csv(backup_file, index=False)
            logger.info(f"Created backup: {backup_file}")
            
            self.df.to_csv(self.csv_file, index=False)
            logger.info(f"Updated main dataset: {self.csv_file}")
    
    def collect_single_country(self, country_name):
        """Collect data for a single country (for testing)"""
        if not self.load_data():
            return False
        
        # Find country in dataset
        mask = self.df['Country'].str.contains(country_name, case=False, na=False)
        if not mask.any():
            logger.error(f"Country '{country_name}' not found in dataset")
            available = self.df['Country'].tolist()[:10]
            logger.info(f"Available countries (sample): {available}")
            return False
        
        country = self.df.loc[mask, 'Country'].iloc[0]
        logger.info(f"Found country: {country}")
        
        data = self.collect_country_data(country)
        if data:
            self.update_dataset(country, data)
            self.save_updated_dataset()
            
            # Print results
            print(f"\n=== Results for {country} ===")
            print(f"Annual procedures: {data.get('annual_procedures', 'Not found')}")
            print(f"Percentage laparoscopic: {data.get('percentage_lap', 'Not found')}%")
            print(f"Trained surgeons: {data.get('trained_surgeons', 'Not found')}")
            print(f"Data year: {data.get('year', 'Not found')}")
            print(f"Notes: {data.get('notes', 'No notes')[:200]}...")
            
            return True
        
        return False
    
    def collect_all_countries(self, start_from=None, continent=None):
        """Collect data for all countries or specific subset"""
        if not self.load_data():
            return False
        
        # Filter countries
        countries_to_process = self.df.copy()
        
        if continent:
            countries_to_process = countries_to_process[
                countries_to_process['Continent'] == continent
            ]
            logger.info(f"Processing {len(countries_to_process)} countries in {continent}")
        
        if start_from:
            start_idx = countries_to_process[
                countries_to_process['Country'] == start_from
            ].index
            if len(start_idx) > 0:
                countries_to_process = countries_to_process.loc[start_idx[0]:]
                logger.info(f"Starting from {start_from}")
        
        # Process countries
        total = len(countries_to_process)
        for idx, row in countries_to_process.iterrows():
            country = row['Country']
            current = idx - countries_to_process.index[0] + 1
            
            logger.info(f"Processing {current}/{total}: {country}")
            
            # Skip if already processed
            if row['Data_Collection_Status'] == 'completed':
                logger.info(f"Skipping {country} - already completed")
                continue
            
            data = self.collect_country_data(country)
            if data:
                self.update_dataset(country, data)
            
            # Save periodically
            if current % 10 == 0:
                self.save_updated_dataset()
                logger.info(f"Saved progress after {current} countries")
            
            # Pause between countries
            time.sleep(5)
        
        # Final save
        self.save_updated_dataset()
        logger.info("Data collection completed!")

def main():
    parser = argparse.ArgumentParser(description='Collect laparoscopic surgery data')
    parser.add_argument('--country', '-c', help='Collect data for specific country')
    parser.add_argument('--continent', help='Process specific continent')
    parser.add_argument('--start-from', help='Start from specific country')
    parser.add_argument('--timeout', '-t', type=int, default=15, help='Claude timeout in seconds')
    
    args = parser.parse_args()
    
    collector = LaparoscopyDataCollector()
    collector.timeout = args.timeout
    
    if args.country:
        success = collector.collect_single_country(args.country)
        sys.exit(0 if success else 1)
    else:
        collector.collect_all_countries(
            start_from=args.start_from,
            continent=args.continent
        )

if __name__ == "__main__":
    main()