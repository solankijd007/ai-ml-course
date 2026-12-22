"""Day 17 — Data Cleaning & Missing Values: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Detect Missing Values & Duplicates
# TODO: Import pandas as pd, numpy as np
# Create a messy DataFrame with at least 1 None/np.nan and 1 duplicate row
# Print df.isna().sum() and df.duplicated().sum()


# 2. Remove Duplicates & Drop Missing Critical Rows
# TODO: Call df.drop_duplicates() and df.dropna(subset=[...])


# 3. Fill Missing Values (Numeric with median/mean, Text with "Unknown")
# TODO: Use df["col"] = df["col"].fillna(...)


# 4. String Cleaning (.str.strip().str.title()) & Column Renaming
# TODO: Clean messy city/name strings and rename a column using df.rename(columns={...})


# 5. Convert Broken Strings to Numbers (`pd.to_numeric(..., errors="coerce")`)
# TODO: Convert prices = pd.Series(["100", "250", "N/A", "400"]) safely and fill NaN with mean
