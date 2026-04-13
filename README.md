# Property Transaction Data Visualizer

This is a small Python project for visualizing and analyzing property transaction data from a CSV file. It performs data cleaning, feature engineering, generates summary tables, and creates various plots to explore trends in property prices and transactions.

## Features

- **Data Loading and Cleaning**: Loads property transaction data, handles missing values, and validates data types.
- **Feature Engineering**: Adds year, month, and winsorized price features for better analysis.
- **Summary Tables**: Generates tables for monthly trends, top counties, property types, and build types.
- **Visualizations**: Creates histograms, line charts, boxplots, and bar charts to visualize the data.

## Dependencies

The following Python packages are required:

- `numpy`
- `pandas`
- `tabulate`
- `matplotlib`
- `seaborn`

## Installation

1. Ensure you have Python 3.x installed on your system.
2. Install the required dependencies using pip:

   ```bash
   pip install numpy pandas tabulate matplotlib seaborn
   ```

## Usage

1. Place the `Property_Transaction.csv` file in the root directory of the project (same level as the `src/` folder).
2. Run the script from the project root:

   ```bash
   python src/dataVisualizer.py
   ```

The script will:
- Load and clean the data
- Perform feature engineering
- Print summary tables to the console
- Display various plots (histograms, line charts, boxplots, bar charts)

## Data Requirements

The CSV file should contain the following columns:
- `price`: Property price (numeric)
- `date_of_transfer`: Date of transfer (string, will be parsed to datetime)
- `property_type`: Type of property (e.g., D, F, O, S, T)
- `old_new`: Whether it's old or new build (Y/N)
- `duration`: Lease duration
- `district`: District code
- `county`: County name

## Output

- **Console Output**: Summary statistics, cleaned data preview, and tabulated results for tables A, B, C, and D.
- **Plots**: Interactive matplotlib/seaborn plots showing:
  - Distribution of log-winsorized prices
  - Monthly transaction volume
  - Monthly median prices
  - Price distribution by property type
  - Median prices in top 10 counties
  - Comparison of new vs. established builds

## Converting Tables to CSV

If you want to save the generated tables to CSV files, you can modify the script by adding the following lines after each table creation:

For Table A:
```python
table_a.to_csv('table_a_monthly_trends.csv', index=False)
```

For Table B:
```python
table_b.to_csv('table_b_top_counties.csv', index=False)
```

For Table C:
```python
table_c.to_csv('table_c_pivot_property_type.csv', index=False)
```

For Table D:
```python
table_d.to_csv('table_d_build_type.csv', index=False)
```

Add these lines in the appropriate sections of the script.

## Technical Details

- **Python Version**: Compatible with Python 3.6+
- **Data Processing**: Uses pandas for data manipulation and numpy for numerical operations.
- **Visualization**: Matplotlib and Seaborn for plotting.
- **Table Formatting**: Tabulate library for console table output.
- **Random Seed**: Set to 42 for reproducible results.
- **Winsorization**: Price outliers are clipped at 1% and 99% quantiles.
- **Date Handling**: Dates are parsed and converted to datetime objects.

## Notes

- The script assumes the CSV file is named `Property_Transaction.csv` and is located in the project root.
- Plots are displayed interactively; ensure your environment supports matplotlib's `show()` function.
- For large datasets, consider increasing pandas display options if needed.