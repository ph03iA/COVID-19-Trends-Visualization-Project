# COVID-19 Trends Visualization Project

A comprehensive Python project that analyzes and visualizes COVID-19 data for India, United States, and Brazil using the Our World in Data (OWID) dataset.

## 📊 Features

- **Daily new cases visualization** - Line charts comparing COVID-19 cases across countries
- **7-day moving average analysis** - Smoothed trend analysis
- **Daily deaths comparison** - Mortality rate visualization
- **Correlation heatmap** - Statistical relationships between metrics
- **Data export** - Cleaned dataset export to CSV
- **Insights summary** - Automated analysis and key statistics

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Download the Dataset

Download the OWID COVID-19 dataset from:
https://ourworldindata.org/covid-19

Save it as `owid-covid-data.csv` in the project directory.

### 3. Run the Analysis

```bash
python covid_trends_visualization.py
```

## 📈 Generated Outputs

The script will generate the following files:

- `daily_new_cases.png` - Daily new COVID-19 cases comparison
- `moving_average_cases.png` - 7-day moving average visualization
- `daily_deaths.png` - Daily death counts comparison
- `correlation_heatmap.png` - Correlation analysis heatmap
- `covid_trends_cleaned.csv` - Filtered and processed dataset

## 🔍 Analysis Steps

1. **Data Loading** - Load OWID COVID-19 dataset
2. **Country Filtering** - Focus on India, United States, and Brazil
3. **Daily Cases Plot** - Visualize daily new cases over time
4. **Moving Average** - Calculate and plot 7-day moving averages
5. **Death Analysis** - Compare daily death counts
6. **Data Export** - Save processed data to CSV
7. **Correlation Analysis** - Statistical relationships between metrics
8. **Insights Generation** - Automated summary of key findings

## 📋 Requirements

- Python 3.7+
- pandas
- matplotlib
- seaborn
- numpy

## 🎯 Key Insights

The analysis provides insights into:
- Peak infection periods for each country
- Case fatality rates
- Temporal patterns in COVID-19 spread
- Statistical correlations between different metrics
- Comparative analysis across countries

## 📝 Usage Examples

### Individual Step Execution

You can also run individual functions:

```python
from covid_trends_visualization import *

# Load data
df = load_covid_data()

# Filter countries
filtered_df = filter_countries(df)

# Create specific visualizations
plot_daily_cases(filtered_df)
plot_daily_deaths(filtered_df)
create_correlation_heatmap(filtered_df)
```

## 🤝 Contributing

Feel free to modify the code to:
- Add more countries
- Include additional metrics
- Create different visualization types
- Add more statistical analyses

## 📄 License

This project is open source and available under the MIT License.
