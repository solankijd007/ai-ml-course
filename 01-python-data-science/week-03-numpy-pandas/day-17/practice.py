"""Day 17 — Data Cleaning & Missing Values: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""
import pandas as pd
import numpy as np

# 1. Detect Missing Values & Duplicates
# TODO: Import pandas as pd, numpy as np
# Create a messy DataFrame with at least 1 None/np.nan and 1 duplicate row
df = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie", "David"],
    "age": [25, 30, None, 35],
    "city": ["New York", "Los Angeles", "Chicago", "Houston"]
})
print("Initial DataFrame:\n", df)
df.loc[2, "name"] = None  # Introduce a missing value
df.loc[3, :] = df.loc[2, :]  # Introduce a duplicate row
print("\nDataFrame with Missing Value and Duplicate:\n", df)

# Print df.isna().sum() and df.duplicated().sum()
print("\nMissing Values per Column:\n", df.isna().sum())
print("Duplicate Rows:", df.duplicated().sum())

# 2. Remove Duplicates & Drop Missing Critical Rows
# TODO: Call df.drop_duplicates() and df.dropna(subset=[...])
removed_duplicates_df = df.drop_duplicates()
print("\nDataFrame after Removing Duplicates:\n", removed_duplicates_df)
dropped_missing_df = removed_duplicates_df.dropna(subset=["name"])
print("\nDataFrame after Dropping Rows with Missing 'name':\n", dropped_missing_df)


# 3. Fill Missing Values (Numeric with median/mean, Text with "Unknown")
# TODO: Use df["col"] = df["col"].fillna(...)
df["age"] = df["age"].fillna(df["age"].median())
df["name"] = df["name"].fillna("Unknown")
print("\nDataFrame after Filling Missing Values:\n", df)


# 4. String Cleaning (.str.strip().str.title()) & Column Renaming
# TODO: Clean messy city/name strings and rename a column using df.rename(columns={...})
df["name"] = df["name"].str.strip().str.title()
df["city"] = df["city"].str.strip().str.title()
df = df.rename(columns={"city": "location"})
print("\nDataFrame after String Cleaning and Column Renaming:\n", df)


# 5. Convert Broken Strings to Numbers (`pd.to_numeric(..., errors="coerce")`)
# TODO: Convert prices = pd.Series(["100", "250", "N/A", "400"]) safely and fill NaN with mean
prices = pd.Series(["100", "250", "N/A", "400"])
prices_numeric = pd.to_numeric(prices, errors="coerce")
prices_filled = prices_numeric.fillna(prices_numeric.mean())
print("\nPrices after Conversion and Filling NaN:\n", prices_filled)
