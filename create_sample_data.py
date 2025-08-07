import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def create_sample_covid_data():
    """Create sample COVID-19 data for demonstration"""
    
    print("🔄 Creating sample COVID-19 dataset...")
    
    # Generate date range from 2020-01-01 to 2023-12-31
    start_date = datetime(2020, 1, 1)
    end_date = datetime(2023, 12, 31)
    date_range = pd.date_range(start=start_date, end=end_date, freq='D')
    
    # Countries to simulate
    countries = ['India', 'United States', 'Brazil']
    
    # Create sample data
    data = []
    
    for country in countries:
        # Generate realistic COVID-19 patterns
        if country == 'India':
            # India pattern: major waves in 2021 and 2022
            base_cases = 1000
            wave1_peak = 400000  # April 2021
            wave2_peak = 300000  # January 2022
            wave3_peak = 150000  # July 2022
        elif country == 'United States':
            # US pattern: multiple waves
            base_cases = 2000
            wave1_peak = 300000  # January 2021
            wave2_peak = 250000  # August 2021
            wave3_peak = 200000  # January 2022
        else:  # Brazil
            # Brazil pattern: major waves
            base_cases = 800
            wave1_peak = 350000  # March 2021
            wave2_peak = 250000  # January 2022
            wave3_peak = 120000  # June 2022
        
        for date in date_range:
            # Add seasonal and wave patterns
            days_since_start = (date - start_date).days
            
            # Base trend with noise
            trend = base_cases + np.random.normal(0, base_cases * 0.1)
            
            # Add wave patterns
            wave1 = wave1_peak * np.exp(-((days_since_start - 450) ** 2) / (2 * 30 ** 2))
            wave2 = wave2_peak * np.exp(-((days_since_start - 750) ** 2) / (2 * 25 ** 2))
            wave3 = wave3_peak * np.exp(-((days_since_start - 900) ** 2) / (2 * 20 ** 2))
            
            # Combine all components
            new_cases = max(0, int(trend + wave1 + wave2 + wave3 + np.random.normal(0, base_cases * 0.2)))
            
            # Calculate cumulative cases
            if len(data) > 0 and data[-1]['location'] == country:
                total_cases = data[-1]['total_cases'] + new_cases
            else:
                total_cases = new_cases
            
            # Calculate deaths (roughly 1-2% of cases)
            death_rate = np.random.uniform(0.01, 0.02)
            new_deaths = max(0, int(new_cases * death_rate + np.random.normal(0, 10)))
            
            # Calculate cumulative deaths
            if len(data) > 0 and data[-1]['location'] == country:
                total_deaths = data[-1]['total_deaths'] + new_deaths
            else:
                total_deaths = new_deaths
            
            data.append({
                'date': date.strftime('%Y-%m-%d'),
                'location': country,
                'new_cases': new_cases,
                'new_deaths': new_deaths,
                'total_cases': total_cases,
                'total_deaths': total_deaths
            })
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Save to CSV
    df.to_csv('owid-covid-data.csv', index=False)
    
    print("✅ Sample dataset created successfully!")
    print(f"📊 Dataset shape: {df.shape}")
    print(f"📅 Date range: {df['date'].min()} to {df['date'].max()}")
    print(f"🌍 Countries: {df['location'].unique()}")
    
    # Show sample data
    print("\n📋 Sample data:")
    print(df.head(10))
    
    return df

if __name__ == "__main__":
    create_sample_covid_data()
