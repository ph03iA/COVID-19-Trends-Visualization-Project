import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime

# Set style for better-looking plots
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

def load_covid_data():
    """Step 1: Load the OWID COVID-19 dataset"""
    try:
        # Try to load the real dataset first
        df = pd.read_csv('compact.csv')
        print("✅ Real OWID COVID-19 dataset loaded successfully!")
        print(f"Dataset shape: {df.shape}")
        print("\nFirst few rows:")
        print(df.head())
        return df
    except FileNotFoundError:
        try:
            # Fallback to sample dataset
            df = pd.read_csv('owid-covid-data.csv')
            print("✅ Sample COVID-19 dataset loaded successfully!")
            print(f"Dataset shape: {df.shape}")
            print("\nFirst few rows:")
            print(df.head())
            return df
        except FileNotFoundError:
            print("❌ Error: No COVID-19 dataset found!")
            print("Please ensure either 'compact.csv' or 'owid-covid-data.csv' is in the directory.")
            return None

def filter_countries(df):
    """Step 2: Filter for 3 countries and convert date column"""
    if df is None:
        return None
    
    # Filter for the three countries
    countries = ['India', 'United States', 'Brazil']
    
    # Handle different column names (location vs country)
    location_col = 'location' if 'location' in df.columns else 'country'
    filtered_df = df[df[location_col].isin(countries)].copy()
    
    # Convert date column to datetime
    filtered_df['date'] = pd.to_datetime(filtered_df['date'])
    
    print(f"✅ Filtered data for {countries}")
    print(f"Filtered dataset shape: {filtered_df.shape}")
    print(f"Date range: {filtered_df['date'].min()} to {filtered_df['date'].max()}")
    
    return filtered_df

def plot_daily_cases(df):
    """Step 3: Plot daily new COVID-19 cases"""
    if df is None:
        return
    
    # Handle different column names
    location_col = 'location' if 'location' in df.columns else 'country'
    
    plt.figure(figsize=(14, 8))
    
    for country in df[location_col].unique():
        country_data = df[df[location_col] == country]
        plt.plot(country_data['date'], country_data['new_cases'], 
                label=country, linewidth=1, alpha=0.7)
    
    plt.title('Daily New COVID-19 Cases by Country', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('New Cases', fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('daily_new_cases.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Daily new cases plot saved as 'daily_new_cases.png'")

def add_moving_average(df):
    """Step 4: Add 7-day moving average"""
    if df is None:
        return None
    
    # Handle different column names
    location_col = 'location' if 'location' in df.columns else 'country'
    
    # Add 7-day moving average for each country
    df['new_cases_ma7'] = df.groupby(location_col)['new_cases'].rolling(
        window=7, min_periods=1).mean().reset_index(0, drop=True)
    
    print("✅ 7-day moving average added to the dataset")
    return df

def plot_moving_average(df):
    """Step 5: Plot 7-day moving average"""
    if df is None:
        return
    
    # Handle different column names
    location_col = 'location' if 'location' in df.columns else 'country'
    
    plt.figure(figsize=(14, 8))
    
    for country in df[location_col].unique():
        country_data = df[df[location_col] == country]
        plt.plot(country_data['date'], country_data['new_cases_ma7'], 
                label=f'{country} (7-day MA)', linewidth=2)
    
    plt.title('7-Day Moving Average of Daily New COVID-19 Cases', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('New Cases (7-day MA)', fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('moving_average_cases.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Moving average plot saved as 'moving_average_cases.png'")

def plot_daily_deaths(df):
    """Step 6: Plot daily deaths"""
    if df is None:
        return
    
    # Handle different column names
    location_col = 'location' if 'location' in df.columns else 'country'
    
    plt.figure(figsize=(14, 8))
    
    for country in df[location_col].unique():
        country_data = df[df[location_col] == country]
        plt.plot(country_data['date'], country_data['new_deaths'], 
                label=country, linewidth=1, alpha=0.7)
    
    plt.title('Daily COVID-19 Deaths by Country', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=12)
    plt.ylabel('New Deaths', fontsize=12)
    plt.legend(fontsize=11)
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('daily_deaths.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Daily deaths plot saved as 'daily_deaths.png'")

def export_to_csv(df):
    """Step 7: Export to CSV"""
    if df is None:
        return
    
    df.to_csv('covid_trends_cleaned.csv', index=False)
    print("✅ Filtered data exported to 'covid_trends_cleaned.csv'")

def create_correlation_heatmap(df):
    """Step 8: Generate correlation heatmap"""
    if df is None:
        return
    
    # Select numeric columns for correlation
    numeric_columns = ['new_cases', 'new_deaths', 'total_cases', 'total_deaths']
    
    # Check which columns exist in the dataset
    available_columns = [col for col in numeric_columns if col in df.columns]
    
    if len(available_columns) < 2:
        print("❌ Not enough numeric columns available for correlation analysis")
        return
    
    # Create correlation matrix
    correlation_matrix = df[available_columns].corr()
    
    plt.figure(figsize=(10, 8))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm', center=0,
                square=True, linewidths=0.5, cbar_kws={"shrink": 0.8})
    plt.title('Correlation Heatmap of COVID-19 Metrics', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('correlation_heatmap.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Correlation heatmap saved as 'correlation_heatmap.png'")

def generate_insights(df):
    """Bonus: Generate insights summary"""
    if df is None:
        return
    
    # Handle different column names
    location_col = 'location' if 'location' in df.columns else 'country'
    
    print("\n" + "="*60)
    print("📊 COVID-19 TRENDS INSIGHTS SUMMARY")
    print("="*60)
    
    for country in df[location_col].unique():
        country_data = df[df[location_col] == country]
        
        print(f"\n🌍 {country}:")
        
        # Peak cases
        max_cases = country_data['new_cases'].max()
        max_cases_date = country_data.loc[country_data['new_cases'].idxmax(), 'date']
        print(f"   • Peak daily cases: {max_cases:,.0f} on {max_cases_date.strftime('%B %d, %Y')}")
        
        # Total cases
        total_cases = country_data['total_cases'].max()
        print(f"   • Total cases: {total_cases:,.0f}")
        
        # Deaths
        max_deaths = country_data['new_deaths'].max()
        total_deaths = country_data['total_deaths'].max()
        print(f"   • Peak daily deaths: {max_deaths:,.0f}")
        print(f"   • Total deaths: {total_deaths:,.0f}")
        
        # Case fatality rate
        if total_cases > 0:
            cfr = (total_deaths / total_cases) * 100
            print(f"   • Case fatality rate: {cfr:.2f}%")

def main():
    """Main function to run all steps"""
    print("🦠 COVID-19 Trends Visualization Project")
    print("="*50)
    
    # Step 1: Load data
    df = load_covid_data()
    if df is None:
        return
    
    # Step 2: Filter countries
    filtered_df = filter_countries(df)
    
    # Step 3: Plot daily cases
    plot_daily_cases(filtered_df)
    
    # Step 4: Add moving average
    filtered_df = add_moving_average(filtered_df)
    
    # Step 5: Plot moving average
    plot_moving_average(filtered_df)
    
    # Step 6: Plot daily deaths
    plot_daily_deaths(filtered_df)
    
    # Step 7: Export to CSV
    export_to_csv(filtered_df)
    
    # Step 8: Create correlation heatmap
    create_correlation_heatmap(filtered_df)
    
    # Bonus: Generate insights
    generate_insights(filtered_df)
    
    print("\n🎉 COVID-19 Trends Visualization complete!")
    print("Generated files:")
    print("   • daily_new_cases.png")
    print("   • moving_average_cases.png")
    print("   • daily_deaths.png")
    print("   • correlation_heatmap.png")
    print("   • covid_trends_cleaned.csv")

if __name__ == "__main__":
    main()
