"""Day 19 — Basic Statistics and EDA: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Mean vs Median vs Mode
# TODO: Import pandas as pd
# Given salaries = pd.Series([40000, 45000, 50000, 45000, 55000, 900000])
# Print mean, median, and mode[0] — observe how the 900k outlier skews the mean!


# 2. Variance, Standard Deviation & Quantiles
# TODO: Print std(), var(), and quantile([0.25, 0.5, 0.75]) for salaries


# 3. IQR Outlier Detection
# TODO: Compute Q1 (0.25), Q3 (0.75), IQR = Q3 - Q1
# Find upper_bound = Q3 + 1.5 * IQR and print values > upper_bound


# 4. Correlation Matrix (`df.corr(numeric_only=True)`)
# TODO: Create a DataFrame with columns ["hours_studied", "practice_qs", "exam_score"]
# Print df.corr(numeric_only=True)


# 5. Pivot Table (`pd.pivot_table`)
# TODO: Create a small sales DataFrame (city, category, revenue)
# Build a pivot_table with index="city", columns="category", values="revenue", aggfunc="sum", fill_value=0
