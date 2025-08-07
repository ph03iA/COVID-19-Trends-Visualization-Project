#!/usr/bin/env python3
"""
Example usage of the COVID-19 visualization functions
This script shows how to use individual functions for custom analysis
"""

from covid_trends_visualization import *

def example_custom_analysis():
    """Example of custom analysis using individual functions"""
    
    print("🔬 Custom COVID-19 Analysis Example")
    print("="*40)
    
    # Step 1: Load data
    print("\n1️⃣ Loading data...")
    df = load_covid_data()
    if df is None:
        print("❌ Cannot proceed without data")
        return
    
    # Step 2: Filter countries
    print("\n2️⃣ Filtering countries...")
    filtered_df = filter_countries(df)
    
    # Step 3: Add moving average
    print("\n3️⃣ Adding moving average...")
    filtered_df = add_moving_average(filtered_df)
    
    # Step 4: Custom analysis - Compare peak periods
    print("\n4️⃣ Custom analysis - Peak periods comparison...")
    
    for country in filtered_df['location'].unique():
        country_data = filtered_df[filtered_df['location'] == country]
        
        # Find peak cases
        peak_cases_idx = country_data['new_cases'].idxmax()
        peak_cases = country_data.loc[peak_cases_idx, 'new_cases']
        peak_date = country_data.loc[peak_cases_idx, 'date']
        
        # Find peak deaths
        peak_deaths_idx = country_data['new_deaths'].idxmax()
        peak_deaths = country_data.loc[peak_deaths_idx, 'new_deaths']
        peak_death_date = country_data.loc[peak_deaths_idx, 'date']
        
        print(f"\n🌍 {country}:")
        print(f"   📈 Peak daily cases: {peak_cases:,.0f} on {peak_date.strftime('%B %d, %Y')}")
        print(f"   💀 Peak daily deaths: {peak_deaths:,.0f} on {peak_death_date.strftime('%B %d, %Y')}")
        
        # Calculate days between peak cases and peak deaths
        days_between = (peak_death_date - peak_date).days
        print(f"   ⏱️  Days between peak cases and deaths: {days_between}")
    
    # Step 5: Create custom visualization
    print("\n5️⃣ Creating custom visualization...")
    
    # Plot cases vs deaths for each country
    fig, axes = plt.subplots(1, 3, figsize=(18, 6))
    
    for i, country in enumerate(filtered_df['location'].unique()):
        country_data = filtered_df[filtered_df['location'] == country]
        
        # Scatter plot of cases vs deaths
        axes[i].scatter(country_data['new_cases'], country_data['new_deaths'], 
                       alpha=0.6, s=20)
        axes[i].set_xlabel('Daily New Cases')
        axes[i].set_ylabel('Daily New Deaths')
        axes[i].set_title(f'{country}\nCases vs Deaths')
        axes[i].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('custom_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    print("✅ Custom analysis plot saved as 'custom_analysis.png'")
    
    # Step 6: Export specific data
    print("\n6️⃣ Exporting specific data...")
    
    # Export only recent data (last 6 months)
    recent_data = filtered_df[filtered_df['date'] >= '2023-01-01']
    recent_data.to_csv('recent_covid_data.csv', index=False)
    print("✅ Recent data exported to 'recent_covid_data.csv'")
    
    print("\n🎉 Custom analysis complete!")

def example_statistical_analysis():
    """Example of statistical analysis"""
    
    print("\n📊 Statistical Analysis Example")
    print("="*35)
    
    # Load and filter data
    df = load_covid_data()
    if df is None:
        return
    
    filtered_df = filter_countries(df)
    
    # Calculate statistics for each country
    stats_summary = {}
    
    for country in filtered_df['location'].unique():
        country_data = filtered_df[filtered_df['location'] == country]
        
        stats = {
            'total_cases': country_data['total_cases'].max(),
            'total_deaths': country_data['total_deaths'].max(),
            'avg_daily_cases': country_data['new_cases'].mean(),
            'avg_daily_deaths': country_data['new_deaths'].mean(),
            'max_daily_cases': country_data['new_cases'].max(),
            'max_daily_deaths': country_data['new_deaths'].max(),
            'case_fatality_rate': (country_data['total_deaths'].max() / 
                                 country_data['total_cases'].max()) * 100
        }
        
        stats_summary[country] = stats
    
    # Print summary
    print("\n📈 Statistical Summary:")
    for country, stats in stats_summary.items():
        print(f"\n🌍 {country}:")
        print(f"   📊 Total cases: {stats['total_cases']:,.0f}")
        print(f"   💀 Total deaths: {stats['total_deaths']:,.0f}")
        print(f"   📈 Average daily cases: {stats['avg_daily_cases']:,.0f}")
        print(f"   💀 Average daily deaths: {stats['avg_daily_deaths']:,.0f}")
        print(f"   📊 Case fatality rate: {stats['case_fatality_rate']:.2f}%")

if __name__ == "__main__":
    print("🦠 COVID-19 Visualization - Example Usage")
    print("="*50)
    
    # Run custom analysis
    example_custom_analysis()
    
    # Run statistical analysis
    example_statistical_analysis()
    
    print("\n✅ All examples completed!")
    print("📁 Generated files:")
    print("   • custom_analysis.png")
    print("   • recent_covid_data.csv")
