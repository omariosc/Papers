#!/usr/bin/env python3
"""
World Map Visualizations for Laparoscopic and Robotic Surgery Data
Creates three world maps:
1. Percentage of laparoscopic surgeries by country
2. Laparoscopic surgeons per 100k population by country  
3. Number of robotic systems by country
"""

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import re
import numpy as np
from pathlib import Path

def clean_numeric_value(value):
    """Clean and extract numeric values from text containing estimates, ranges, symbols, etc."""
    if pd.isna(value) or value == -1 or value == '-1':
        return -1
    
    if isinstance(value, (int, float)):
        return float(value)
    
    value = str(value)
    
    # Handle special cases first
    if 'no capacity' in value.lower() or 'no program' in value.lower() or 'not available' in value.lower():
        return 0
    
    # Remove common text patterns and symbols
    value = re.sub(r'\s*\(est\.?\)\s*', '', value, flags=re.IGNORECASE)
    value = re.sub(r'\s*\(estimate\)\s*', '', value, flags=re.IGNORECASE)
    value = re.sub(r'[~≥≤<>]', '', value)
    value = re.sub(r'[￼]', '', value)  # Remove special unicode characters
    value = value.replace(',', '')
    
    # Handle ranges - take the first number
    if '–' in value or '-' in value:
        parts = re.split('[–-]', value)
        if parts and parts[0].strip():
            value = parts[0].strip()
    
    # Handle plus signs (like 1000+)
    if '+' in value:
        value = value.replace('+', '')
    
    # Extract numbers
    numbers = re.findall(r'\d+\.?\d*', value)
    if numbers:
        try:
            return float(numbers[0])
        except:
            return -1
    
    return -1

def clean_percentage_value(value):
    """Clean percentage values and convert to numeric"""
    if pd.isna(value) or value == -1 or value == '-1':
        return -1
    
    if isinstance(value, (int, float)):
        return float(value)
    
    value = str(value)
    
    # Handle special cases first
    if 'no capacity' in value.lower() or 'no program' in value.lower() or 'not available' in value.lower():
        return 0
    
    # Remove common text patterns and symbols
    value = re.sub(r'\s*\(est\.?\)\s*', '', value, flags=re.IGNORECASE)
    value = re.sub(r'\s*\(estimate\)\s*', '', value, flags=re.IGNORECASE)
    value = re.sub(r'[~≥≤<>%]', '', value)
    value = re.sub(r'[￼]', '', value)  # Remove special unicode characters
    value = value.replace(',', '')
    
    # Handle ranges - take the first number
    if '–' in value or '-' in value:
        parts = re.split('[–-]', value)
        if parts and parts[0].strip():
            value = parts[0].strip()
    
    # Handle plus signs
    if '+' in value:
        value = value.replace('+', '')
    
    # Extract numbers
    numbers = re.findall(r'\d+\.?\d*', value)
    if numbers:
        try:
            return float(numbers[0])
        except:
            return -1
    
    return -1

def standardize_country_name(country):
    """Standardize country names to match ISO country codes"""
    country_mapping = {
        'United States': 'United States of America',
        'UK': 'United Kingdom',
        'United Kingdom': 'United Kingdom',
        'South Korea': 'Republic of Korea',
        'Russia': 'Russian Federation',
        'Democratic Republic of the Congo': 'Congo (Democratic Republic of the)',
        'Republic of Korea (South Korea)': 'Republic of Korea',
        'Bolivia (Plurinational State of)': 'Bolivia',
        'Iran (Islamic Republic of)': 'Iran',
        'Lao People\'s Democratic Republic (Laos)': 'Laos',
        'Syrian Arab Republic (Syria)': 'Syria',
        'Venezuela (Bolivarian Republic of)': 'Venezuela',
        'Viet Nam (Vietnam)': 'Vietnam',
        'United Kingdom (Great Britain & N. Ireland)': 'United Kingdom',
        'United States of America': 'United States of America'
    }
    
    return country_mapping.get(country, country)

def process_laparoscopy_data():
    """Process laparoscopy data and return cleaned dataframes"""
    lap_file = Path('/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/ALSGBI 2025/docs/68/laparoscopy_by_continent.csv')
    df = pd.read_csv(lap_file)
    
    # Clean and process the data
    df_clean = df.copy()
    df_clean['Country_Clean'] = df_clean['Country'].apply(standardize_country_name)
    df_clean['Percentage_Clean'] = df_clean['Laparoscopic Procedures (% of all surgeries)'].apply(clean_percentage_value)
    df_clean['Surgeons_per_100k_Clean'] = df_clean['Lap. Surgeons per 100k'].apply(clean_numeric_value)
    
    # Filter out aggregate entries and focus on individual countries
    exclude_patterns = ['Many low-income', 'European Union', 'Small European nations', 'Small Caribbean nations', 
                       'Many small Pacific nations', 'Other Pacific Island nations']
    
    mask = ~df_clean['Country'].str.contains('|'.join(exclude_patterns), na=False)
    df_clean = df_clean[mask]
    
    return df_clean

def process_robotic_data():
    """Process robotic systems data and return cleaned dataframe"""
    robot_file = Path('/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/ALSGBI 2025/docs/68/robotic_systems_by_country.csv')
    df = pd.read_csv(robot_file)
    
    df_clean = df.copy()
    df_clean['Country_Clean'] = df_clean['Country'].apply(standardize_country_name)
    df_clean['Systems_Clean'] = df_clean['Installed Systems'].apply(clean_numeric_value)
    
    return df_clean

def create_world_map(data_dict, title, color_title, filename, log_scale=False):
    """Create a world map visualization"""
    # Create the choropleth map
    fig = go.Figure(data=go.Choropleth(
        locations=list(data_dict.keys()),
        z=list(data_dict.values()),
        locationmode='country names',
        colorscale=[
            [0.0, '#d9d9d9'],      # Light grey for missing data (-1)
            [0.1, '#f7fbff'],      # Very light blue
            [0.3, '#deebf7'],      # Light blue
            [0.5, '#9ecae1'],      # Medium blue
            [0.7, '#4292c6'],      # Darker blue
            [0.9, '#2171b5'],      # Dark blue
            [1.0, '#084594']       # Darkest blue
        ],
        zmid=0 if not log_scale else None,
        colorbar=dict(
            title=color_title,
            title_font_size=14,
            tickfont_size=12
        ),
        hovertemplate='<b>%{location}</b><br>' + 
                     color_title + ': %{z}<br>' +
                     '<extra></extra>'
    ))
    
    fig.update_layout(
        title={
            'text': title,
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 18, 'family': 'Arial, sans-serif'}
        },
        geo=dict(
            showframe=False,
            showcoastlines=True,
            projection_type='natural earth',
            lataxis_range=[-60, 85]  # Exclude Antarctica
        ),
        width=1200,
        height=700,
        font=dict(family="Arial, sans-serif", size=12)
    )
    
    # Save the plot
    fig.write_html(filename.with_suffix('.html'))
    fig.write_image(filename.with_suffix('.png'), width=1200, height=700, scale=2)
    print(f"Created: {filename.with_suffix('.png')}")

def create_modern_world_map(data_dict, title, color_title, filename, log_scale=False):
    """Create a modern world map visualization with improved styling"""
    # Combine all data including zeros for single colorscale
    combined_data = {}
    unavailable_countries = []
    
    for k, v in data_dict.items():
        if v == -1:
            unavailable_countries.append(k)
        else:
            # Cap values at 500 for robotic systems, convert per 100k to per million with categories
            if 'Systems' in color_title and v > 500:
                combined_data[k] = 500
            elif 'per 100k' in color_title:
                # Convert to per million and categorize
                per_million = v * 10
                if per_million >= 10:
                    combined_data[k] = 3  # >10 per million
                elif per_million >= 1:
                    combined_data[k] = 2  # 1-10 per million  
                else:
                    combined_data[k] = 1  # <1 per million
            else:
                combined_data[k] = v
    
    # Create the main choropleth map
    fig = go.Figure()
    
    # Create custom hover text for capped values
    hover_text = []
    for location in combined_data.keys():
        original_value = data_dict[location] 
        if 'Systems' in color_title and original_value > 500:
            hover_text.append(f'<b>{location}</b><br>{color_title}: >500<extra></extra>')
        elif 'per 100k' in color_title:
            per_million = original_value * 10
            if per_million >= 10:
                hover_text.append(f'<b>{location}</b><br>Surgeons per million: >10<extra></extra>')
            elif per_million >= 1:
                hover_text.append(f'<b>{location}</b><br>Surgeons per million: {per_million:.1f}<extra></extra>')
            else:
                hover_text.append(f'<b>{location}</b><br>Surgeons per million: <1<extra></extra>')
        else:
            hover_text.append(f'<b>{location}</b><br>{color_title}: {combined_data[location]}<extra></extra>')
    
    # Add choropleth for all available data (including zeros) with modern color scheme
    fig.add_trace(go.Choropleth(
        locations=list(combined_data.keys()),
        z=list(combined_data.values()),
        locationmode='country names',
        customdata=hover_text,
        colorscale=[
            [0.0, '#ffffff'],      # White for zero
            [0.1, '#e8f4fd'],      # Very light blue
            [0.3, '#b8dcf2'],      # Light blue  
            [0.5, '#7fb3d3'],      # Medium light blue
            [0.7, '#4e88a8'],      # Medium blue
            [0.9, '#2e5984'],      # Dark blue
            [1.0, '#1a365d']       # Very dark blue
        ],
        colorbar=dict(
            title='Surgeons per million' if 'per 100k' in color_title else color_title,
            title_font_size=16,
            title_font_color='#2d3748',
            tickfont_size=12,
            tickfont_color='#4a5568',
            len=0.6,
            thickness=16,
            x=0.02,
            xanchor='left',
            y=0.02,
            yanchor='bottom',
            orientation='h',
            bgcolor='rgba(255,255,255,0)',
            borderwidth=0,
            tickmode='array',
            tickvals=[0, 1, 2, 3] if 'per 100k' in color_title else ([0, max(combined_data.values()) // 4, max(combined_data.values()) // 2, 
                     3 * max(combined_data.values()) // 4, max(combined_data.values())] if combined_data.values() else [0]),
            ticktext=['0', '<1', '1-10', '>10'] if 'per 100k' in color_title else (['0', str(max(combined_data.values()) // 4), str(max(combined_data.values()) // 2), 
                     str(3 * max(combined_data.values()) // 4), 
                     '>500' if 'Systems' in color_title else str(max(combined_data.values()))] if combined_data.values() else ['0'])
        ),
        hovertemplate='%{customdata}',
        showscale=False if 'per 100k' in color_title else True
    ))
    
    # Add unavailable countries in darker grey
    if unavailable_countries:
        fig.add_trace(go.Choropleth(
            locations=unavailable_countries,
            z=[0] * len(unavailable_countries),
            locationmode='country names',
            colorscale=[[0, '#cbd5e0'], [1, '#cbd5e0']],
            showscale=False,
            hovertemplate='<b>%{location}</b><br>Data not available<extra></extra>'
        ))
    
    fig.update_layout(
        geo=dict(
            showframe=False,
            showcoastlines=True,
            coastlinecolor='#cbd5e0',
            projection_type='natural earth',
            bgcolor='rgba(0,0,0,0)',
            lataxis_range=[-60, 85]  # Exclude Antarctica
        ),
        width=1200,
        height=600,
        font=dict(family="Inter, -apple-system, sans-serif", size=10, color='#4a5568'),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=0, r=0, t=0, b=0, pad=0),
        # Add legend
        annotations=(
            # Special ordinal legend for per 100k maps
            [
                # Title
                dict(
                    x=0.02,
                    y=0.16,
                    xref='paper',
                    yref='paper',
                    text='Surgeons per million',
                    showarrow=False,
                    font=dict(size=16, color='#2d3748', family='Inter, -apple-system, sans-serif'),
                    xanchor='left',
                    yanchor='bottom'
                ),
                # N/A square
                dict(
                    x=0.02,
                    y=0.11,
                    xref='paper',
                    yref='paper',
                    text='■',
                    showarrow=False,
                    font=dict(size=24, color='#cbd5e0', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='middle'
                ),
                # 0 square  
                dict(
                    x=0.08,
                    y=0.11,
                    xref='paper',
                    yref='paper',
                    text='■',
                    showarrow=False,
                    font=dict(size=24, color='#ffffff', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='middle'
                ),
                # <1 square
                dict(
                    x=0.14,
                    y=0.11,
                    xref='paper',
                    yref='paper',
                    text='■',
                    showarrow=False,
                    font=dict(size=24, color='#b8dcf2', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='middle'
                ),
                # 1-10 square
                dict(
                    x=0.20,
                    y=0.11,
                    xref='paper',
                    yref='paper',
                    text='■',
                    showarrow=False,
                    font=dict(size=24, color='#4e88a8', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='middle'
                ),
                # >10 square
                dict(
                    x=0.26,
                    y=0.11,
                    xref='paper',
                    yref='paper',
                    text='■',
                    showarrow=False,
                    font=dict(size=24, color='#1a365d', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='middle'
                ),
                # N/A label
                dict(
                    x=0.02,
                    y=0.07,
                    xref='paper',
                    yref='paper',
                    text='N/A',
                    showarrow=False,
                    font=dict(size=12, color='#4a5568', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='top'
                ),
                # 0 label
                dict(
                    x=0.08,
                    y=0.07,
                    xref='paper',
                    yref='paper',
                    text='0',
                    showarrow=False,
                    font=dict(size=12, color='#4a5568', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='top'
                ),
                # <1 label
                dict(
                    x=0.14,
                    y=0.07,
                    xref='paper',
                    yref='paper',
                    text='<1',
                    showarrow=False,
                    font=dict(size=12, color='#4a5568', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='top'
                ),
                # 1-10 label
                dict(
                    x=0.20,
                    y=0.07,
                    xref='paper',
                    yref='paper',
                    text='1-10',
                    showarrow=False,
                    font=dict(size=12, color='#4a5568', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='top'
                ),
                # >10 label
                dict(
                    x=0.26,
                    y=0.07,
                    xref='paper',
                    yref='paper',
                    text='>10',
                    showarrow=False,
                    font=dict(size=12, color='#4a5568', family='Inter, -apple-system, sans-serif'),
                    xanchor='center',
                    yanchor='top'
                )
            ] if 'per 100k' in color_title else [
                # N/A text
                dict(
                    x=0.02,
                    y=0.13,
                    xref='paper',
                    yref='paper',
                    text='N/A',
                    showarrow=False,
                    font=dict(size=18, color='#4a5568', family='Inter, -apple-system, sans-serif'),
                    xanchor='left',
                    yanchor='bottom'
                ),
                # N/A square
                dict(
                    x=0.055,
                    y=0.135,
                    xref='paper',
                    yref='paper',
                    text='■',
                    showarrow=False,
                    font=dict(size=18, color='#cbd5e0', family='Inter, -apple-system, sans-serif'),
                    xanchor='left',
                    yanchor='bottom'
                )
            ]
        )
    )
    
    # Save the plot
    fig.write_html(filename.with_suffix('.html'))
    fig.write_image(filename.with_suffix('.png'), width=1200, height=600, scale=2)
    print(f"Created: {filename.with_suffix('.png')}")

def main():
    print("Processing laparoscopic surgery data...")
    lap_data = process_laparoscopy_data()
    
    print("Processing robotic systems data...")
    robot_data = process_robotic_data()
    
    # Create output directories
    lap_dir = Path('/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/ALSGBI 2025/docs/68/visualizations/laparoscopy')
    robot_dir = Path('/Users/scsoc/Library/CloudStorage/OneDrive-UniversityofLeeds/University/PhD/Conferences/ALSGBI 2025/docs/68/visualizations/robotic')
    
    # Map 1: Percentage of laparoscopic surgeries
    print("\nCreating Map 1: Percentage of laparoscopic surgeries...")
    percentage_data = {}
    for _, row in lap_data.iterrows():
        country = row['Country_Clean']
        value = row['Percentage_Clean']
        if value != -1:
            percentage_data[country] = value
        else:
            percentage_data[country] = -1  # Will be shown in grey
    
    create_modern_world_map(
        percentage_data,
        'Percentage of All Surgeries that are Laparoscopic by Country',
        'Percentage (%)',
        lap_dir / 'laparoscopic_percentage_world_map'
    )
    
    # Map 2: Laparoscopic surgeons per 100k
    print("Creating Map 2: Laparoscopic surgeons per 100k...")
    surgeons_data = {}
    for _, row in lap_data.iterrows():
        country = row['Country_Clean']
        value = row['Surgeons_per_100k_Clean']
        if value != -1:
            surgeons_data[country] = value
        else:
            surgeons_data[country] = -1
    
    create_modern_world_map(
        surgeons_data,
        'Trained Laparoscopic Surgeons per 100,000 Population by Country',
        'Surgeons per 100k',
        lap_dir / 'laparoscopic_surgeons_per_100k_world_map'
    )
    
    # Map 3: Robotic systems by country
    print("Creating Map 3: Robotic systems by country...")
    systems_data = {}
    for _, row in robot_data.iterrows():
        country = row['Country_Clean']
        value = row['Systems_Clean']
        if value != -1:
            systems_data[country] = value
        else:
            systems_data[country] = -1
    
    create_modern_world_map(
        systems_data,
        'Number of Robotic Surgery Systems by Country',
        'Number of Systems',
        robot_dir / 'robotic_systems_world_map',
        log_scale=True
    )
    
    print("\nAll world maps created successfully!")
    print(f"Laparoscopy maps saved to: {lap_dir}")
    print(f"Robotic systems map saved to: {robot_dir}")

if __name__ == "__main__":
    main()