import numpy as np
import pandas as pd
import tabulate as tb
import matplotlib.pyplot as plt
import seaborn as sns


print ("...")
pd.set_option('display.max_columns', 50)
pd.set_option('display.width', 120)

RANDOM_SEED = 42
np.random.seed(RANDOM_SEED)


# =============================================================
# TASK 1 — Load the dataset and run basic checks
# =============================================================

DATA_PATH = "Property_Transaction.csv"  # update if needed

df = pd.read_csv(DATA_PATH)
print("Shape after loading:", df.shape)
print("\nColumns:", df.columns.tolist())
print("\nFirst few rows:")
print(df.head())

# Confirm required columns are present
required_cols = ["price", "date_of_transfer", "property_type",
                 "old_new", "duration", "district", "county"]
missing_cols = [c for c in required_cols if c not in df.columns]
print("\nMissing required columns:", missing_cols if missing_cols else "None — all present ✓")

# Check date and price types before cleaning
print("\ndtype of date_of_transfer:", df["date_of_transfer"].dtype)
print("dtype of price:", df["price"].dtype)

# =============================================================
# TASK 2 — Minimal cleaning
# =============================================================

# Drop Unnamed: 0 if present
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])
    print("\nDropped 'Unnamed: 0' column.")

# Keep only required columns
keep_cols = ["price", "date_of_transfer", "property_type",
             "old_new", "duration", "district", "county"]
df = df[[c for c in keep_cols if c in df.columns]].copy()

# Parse date_of_transfer
df["date_of_transfer"] = pd.to_datetime(df["date_of_transfer"], errors="coerce")

# Ensure price is numeric
df["price"] = pd.to_numeric(df["price"], errors="coerce")

# Record counts before dropping invalid rows
n_before = len(df)
n_bad_date = df["date_of_transfer"].isna().sum()
n_bad_price = (df["price"].isna() | (df["price"] <= 0)).sum()

# Remove invalid records
df = df[df["date_of_transfer"].notna()]
df = df[df["price"].notna() & (df["price"] > 0)]

print(f"\nRows before cleaning:        {n_before:,}")
print(f"Removed (bad/missing date):  {n_bad_date:,}")
print(f"Removed (missing/<=0 price): {n_bad_price:,}")
print(f"Rows after cleaning:         {len(df):,}")

print("\nShape after cleaning:", df.shape)
print(df.head())

# =============================================================
# TASK 3 — Feature engineering
# =============================================================

# Year and month features
df["year"]       = df["date_of_transfer"].dt.year
df["month"]      = df["date_of_transfer"].dt.month
df["year_month"] = df["date_of_transfer"].dt.to_period("M").astype(str)

# Winsorise price at 1%–99%
lo, hi = df["price"].quantile([0.01, 0.99])
df["price_w"] = df["price"].clip(lower=lo, upper=hi)
print(f"\nWinsorisation bounds: lower = £{lo:,.0f}, upper = £{hi:,.0f}")

# Log of winsorised price
df["log_price_w"] = np.log(df["price_w"])

print("\nNew features preview:")
print(df[["price", "price_w", "log_price_w", "year", "month", "year_month"]].head(10))

print("\nSummary stats for price_w:")
print(df["price_w"].describe(percentiles=[0.01, 0.25, 0.5, 0.75, 0.99]))

# =============================================================
# TASK 4 — Required tables
# =============================================================

# Table A: Monthly trends
table_a = df.groupby('year_month').agg(
    transaction_count=('price_w', 'count'),
    median_price_w=('price_w', 'median')
).reset_index()

print("\nTable A: Monthly Trends")
print(tb.tabulate(table_a.head(10), headers='keys', tablefmt='psql', showindex=False))

# Table B: Geography (Top 10 counties)

table_b = df.groupby('county').agg(
    transaction_count=('price_w', 'count'),
    median_price_w=('price_w', 'median')
).sort_values('transaction_count', ascending=False).head(10).reset_index()

print("\nTable B: Top 10 Counties by Transactions")
print(tb.tabulate(table_b, headers='keys', tablefmt='psql', showindex=False))

# Table C: Required pivot table

table_c = df.pivot_table(
    values='price_w',
    index='year_month',
    columns='property_type',
    aggfunc='median'
).reset_index()

# D = detached, F = flats, O = other, S = semi-detached, T = terrace
print("\nTable C: Median Price by Month and Property Type")
print(tb.tabulate(table_c.head(10), headers='keys', tablefmt='psql', showindex=False))

# =============================================================
# TASK 5 — Required figures
# =============================================================

sns.set_theme(style="whitegrid")

# 1. Histogram of log_price_w
plt.figure(figsize=(8, 5))
sns.histplot(df['log_price_w'], kde=True, color='skyblue')
plt.title('Figure 1: Distribution of Log-Winsorised Prices')
plt.xlabel('Log Price')
plt.ylabel('Frequency')
plt.show()

# 2. Monthly Transaction Volume (Line Chart)
monthly_vol = df.groupby('year_month').size()
plt.figure(figsize=(10, 5))
monthly_vol.plot(kind='line', marker='o', color='teal')
plt.title('Figure 2: Monthly Transaction Volume')
plt.xlabel('Month')
plt.ylabel('Number of Transactions')
plt.xticks(rotation=45)
plt.show()

# 3. Monthly Median Price (Line Chart)
monthly_med = df.groupby('year_month')['price_w'].median()
plt.figure(figsize=(10, 5))
monthly_med.plot(kind='line', marker='s', color='coral')
plt.title('Figure 3: Monthly Median Winsorised Price')
plt.xlabel('Month')
plt.ylabel('Median Price (£)')
plt.xticks(rotation=45)
plt.show()

# 4. Boxplot of price_w by property_type
plt.figure(figsize=(8, 6))
sns.boxplot(x='property_type', y='price_w', data=df, palette='Set2')
plt.title('Figure 4: Price Distribution by Property Type')
plt.xlabel('Property Type')
plt.ylabel('Price (£)')
plt.show()

# 5. Bar chart for top 10 counties (median price_w)
table_b_local = df.groupby('county').agg(
    transaction_count=('price_w', 'count'),
    median_price_w=('price_w', 'median')
).sort_values('transaction_count', ascending=False).head(10).reset_index()

plt.figure(figsize=(10, 6))
sns.barplot(x='median_price_w', y='county', data=table_b_local, palette='viridis')
plt.title('Figure 5: Median Price in Top 10 Most Active Counties')
plt.xlabel('Median Price (£)')
plt.ylabel('County')
plt.tight_layout()
plt.show()

# =============================================================
# TASK 5 — Required additional segmentation
# =============================================================

# Table D: Transaction count and median price_w by old_new
table_d = df.groupby('old_new').agg(
    transaction_count=('price_w', 'count'),
    median_price_w=('price_w', 'median')
).reset_index()

print("\nTable D: Transactions and Median Price by Build Type")
print(tb.tabulate(table_d, headers='keys', tablefmt='psql', showindex=False))

# Figure: Bar chart visualising the comparison 
plt.figure(figsize=(6, 5))
plt.bar(table_d['old_new'], table_d['median_price_w'], color=['gray', 'blue'])
plt.title('Median Price: New Build vs Established')
plt.xlabel('Old/New (N=Old, Y=New)')
plt.ylabel('Median Price (£)')
plt.show()