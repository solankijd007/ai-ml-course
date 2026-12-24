"""Day 19 — Basic Statistics and EDA: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""
import pandas as pd

# 1. Mean vs Median vs Mode
# TODO: Import pandas as pd
# Given salaries = pd.Series([40000, 45000, 50000, 45000, 55000, 900000])
# Print mean, median, and mode[0] — observe how the 900k outlier skews the mean!
salaries = pd.Series([40000, 45000, 50000, 45000, 55000, 900000])
print("Mean:", salaries.mean())
print("Median:", salaries.median())
print("Mode:", salaries.mode()[0])

# 2. Variance, Standard Deviation & Quantiles
# TODO: Print std(), var(), and quantile([0.25, 0.5, 0.75]) for salaries
print("Standard Deviation:", salaries.std())
print("Variance:", salaries.var())
print("Quantiles:\n", salaries.quantile([0.25, 0.5, 0.75]))


# 3. IQR Outlier Detection
# TODO: Compute Q1 (0.25), Q3 (0.75), IQR = Q3 - Q1
# Find upper_bound = Q3 + 1.5 * IQR and print values > upper_bound
Q1 = salaries.quantile(0.25)
Q3 = salaries.quantile(0.75)
IQR = Q3 - Q1
upper_bound = Q3 + 1.5 * IQR
print("Upper Bound:", upper_bound)
print("Outliers:", salaries[salaries > upper_bound])

# 4. Correlation Matrix (`df.corr(numeric_only=True)`)
# TODO: Create a DataFrame with columns ["hours_studied", "practice_qs", "exam_score"]
# Print df.corr(numeric_only=True)
df = pd.DataFrame({
    "hours_studied": [1, 2, 3, 4, 5],
    "practice_qs": [10, 20, 30, 40, 50],
    "exam_score": [50, 60, 70, 80, 90]
})
print(df.corr(numeric_only=True))


# 5. Pivot Table (`pd.pivot_table`)
# TODO: Create a small sales DataFrame (city, category, revenue)
# Build a pivot_table with index="city", columns="category", values="revenue", aggfunc="sum", fill_value=0
sales_data = pd.DataFrame({
    "city": ["New York", "Los Angeles", "New York", "Los Angeles", "Chicago"],
    "category": ["Electronics", "Electronics", "Clothing", "Clothing", "Electronics"],
    "revenue": [1000, 1500, 2000, 2500, 3000]
})
pivot_table = pd.pivot_table(sales_data, index="city", columns="category", values="revenue", aggfunc="sum", fill_value=0)
print(pivot_table)
