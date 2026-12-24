"""Day 20 — DateTime Series & Feature Encoding: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Convert strings to datetime & extract .dt parts
# TODO: Import pandas as pd
# Create dates = pd.Series(["2026-01-05", "2026-02-14", "2026-03-21"])
# Convert using pd.to_datetime(), then print year, month, and day_name()


# 2. Monthly Revenue Aggregation
# TODO: Create a DataFrame with "date" and "revenue" across Jan & Feb
# Extract "month" using .dt.strftime("%Y-%m") and compute monthly revenue sum


# 3. Binary Mapping (.map())
# TODO: Convert churn = pd.Series(["Yes", "No", "Yes", "No"]) into 1s and 0s using .map()


# 4. Ordinal Mapping (.map())
# TODO: Convert priority = pd.Series(["Low", "High", "Medium", "Low"]) -> {"Low": 0, "Medium": 1, "High": 2}


# 5. One-Hot Encoding (pd.get_dummies)
# TODO: Create df = pd.DataFrame({"city": ["Mumbai", "Delhi", "Pune", "Mumbai"], "spend": [100, 200, 150, 300]})
# Apply pd.get_dummies(df, columns=["city"], dtype=int) and print result
