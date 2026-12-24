"""Day 19 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""
import pandas as pd
# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Mean vs Median on Skewed Data
# Given `response_times_ms = pd.Series([120, 135, 110, 140, 125, 130, 4500])`:
#   1. Calculate Mean, Median, and Standard Deviation
#   2. Print which metric (Mean or Median) better represents a "typical" request and why
print("--- Exercise 1: Mean vs Median ---")
# TODO: Write your code below
response_times_ms = pd.Series([120, 135, 110, 140, 125, 130, 4500])
mean_response_time = response_times_ms.mean()
median_response_time = response_times_ms.median()
print("Mean Response Time:", mean_response_time)
print("Median Response Time:", median_response_time)
if mean_response_time > median_response_time:
    print("Median better represents a typical request due to the outlier (4500 ms) skewing the mean.")



# Exercise 2: Mode for Categorical Missing Values
# Given `plans = pd.Series(["Pro", "Free", "Pro", None, "Enterprise", "Pro", None])`:
#   1. Find the most frequent value using `.mode()[0]`
#   2. Fill missing values with that mode and print `.value_counts()`
print("\n--- Exercise 2: Mode Imputation ---")
# TODO: Write your code below
plans = pd.Series(["Pro", "Free", "Pro", None, "Enterprise", "Pro", None])
mode_plan = plans.mode()[0]
plans_filled = plans.fillna(mode_plan)
print("Most Frequent Plan (Mode):", mode_plan)
print("Value Counts after Filling Missing Values:\n", plans_filled.value_counts())


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: IQR Outlier Detector Function
# Write a function `find_outliers(series: pd.Series) -> pd.Series` using Q1, Q3, and 1.5*IQR.
# Test it on `scores = pd.Series([55, 62, 65, 68, 70, 72, 75, 78, 12, 99])`
# (Note: check both low outliers < Q1 - 1.5*IQR and high outliers > Q3 + 1.5*IQR!)
print("\n--- Exercise 3: IQR Outlier Detector ---")
# TODO: Write your code below 
def find_outliers(series: pd.Series) -> pd.Series:
    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)
    iqr = q3 - q1
    low_bound = q1 - 1.5 * iqr
    high_bound = q3 + 1.5 * iqr
    return series[(series < low_bound) | (series > high_bound)]

score = pd.Series([55, 62, 65, 68, 70, 72, 75, 78, 12, 99])
print(f"Outliers: {find_outliers(score)}")


# Exercise 4: Correlation Analysis
# Given:
#   ads = pd.DataFrame({
#       "tv_budget": [10, 20, 30, 40, 50],
#       "social_budget": [5, 15, 25, 35, 45],
#       "unlucky_metric": [9, 2, 8, 1, 7],
#       "sales": [100, 180, 260, 350, 430],
#   })
# Compute `ads.corr(numeric_only=True)` and print which column has the strongest correlation with `"sales"`.
print("\n--- Exercise 4: Correlation Matrix ---")
# TODO: Write your code below
ads = pd.DataFrame({
    "tv_budget": [10, 20, 30, 40, 50],
    "social_budget": [5, 15, 25, 35, 45],
    "unlucky_metric": [9, 2, 8, 1, 7],
    "sales": [100, 180, 260, 350, 430],
})
print("Correlation with sales:\n", ads.corr(numeric_only=True))
print("Column with strongest correlation with sales:\n ", ads.corr(numeric_only=True).sales.abs().idxmax())


# Exercise 5: Pivot Table Report
# Given:
#   orders = pd.DataFrame({
#       "month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar"],
#       "category": ["Laptop", "Mouse", "Laptop", "Mouse", "Laptop", "Mouse"],
#       "revenue": [120000, 5000, 150000, 7500, 135000, 6000],
#   })
# Create a pivot table showing `total revenue` with `index="month"` and `columns="category"`.
print("\n--- Exercise 5: Pivot Table ---")
# TODO: Write your code below
orders = pd.DataFrame({
    "month": ["Jan", "Jan", "Feb", "Feb", "Mar", "Mar"],
    "category": ["Laptop", "Mouse", "Laptop", "Mouse", "Laptop", "Mouse"],
    "revenue": [120000, 5000, 150000, 7500, 135000, 6000],
})
print("Pivot Table: \n", orders.pivot_table(index="month", columns="category", values="revenue", aggfunc="sum"))
