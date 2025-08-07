import pandas as pd

def examine_compact_csv():
    """Examine the structure of compact.csv"""
    
    print("🔍 Examining compact.csv file...")
    
    try:
        # Read just the first few rows to understand structure
        df = pd.read_csv('compact.csv', nrows=10)
        
        print(f"✅ File loaded successfully!")
        print(f"📊 Shape: {df.shape}")
        print(f"📋 Columns: {list(df.columns)}")
        
        print("\n📋 First 10 rows:")
        print(df.head(10))
        
        # Check for our target countries
        if 'location' in df.columns:
            print(f"\n🌍 Unique locations: {df['location'].nunique()}")
            print(f"📋 Sample locations: {df['location'].unique()[:10]}")
            
            # Check if our target countries exist
            target_countries = ['India', 'United States', 'Brazil']
            available_countries = df[df['location'].isin(target_countries)]['location'].unique()
            print(f"\n🎯 Target countries found: {available_countries}")
        
        # Check date range if date column exists
        if 'date' in df.columns:
            print(f"\n📅 Date range: {df['date'].min()} to {df['date'].max()}")
        
        # Check for COVID-19 related columns
        covid_columns = [col for col in df.columns if any(keyword in col.lower() for keyword in ['case', 'death', 'covid'])]
        print(f"\n🦠 COVID-19 related columns: {covid_columns}")
        
    except Exception as e:
        print(f"❌ Error reading file: {e}")

if __name__ == "__main__":
    examine_compact_csv()
