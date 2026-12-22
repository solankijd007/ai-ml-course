"""Day 17 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""
import pandas as pd

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Find & Count Missing Values
# Given:
#   df = pd.DataFrame({
#       "name": ["Amit", "Priya", None, "Neha"],
#       "age": [25, None, 30, 28],
#       "salary": [50000, 60000, None, None],
#   })
# 1. Print missing value count per column (`isna().sum()`)
# 2. Print total missing cells in the entire DataFrame
print("--- Exercise 1: Missing Value Audit ---")
# TODO: Write your code below
df = pd.DataFrame({
    "name": ["Amit", "Priya", None, "Neha"],
    "age": [25, None, 30, 28],
    "salary": [50000, 60000, None, None],
})
print("Missing Values per Column:\n", df.isna().sum())
total_missing = df.isna().sum().sum()
print("Total Missing Cells in DataFrame:", total_missing)


# Exercise 2: Fill Missing Values (Numeric + Text)
# Using a copy of the DataFrame above:
#   1. Drop rows where `"name"` is missing
#   2. Fill missing `"age"` with median age
#   3. Fill missing `"salary"` with mean salary
# Verify `df.isna().sum()` is all 0!
print("\n--- Exercise 2: Clean Missing Values ---")
# TODO: Write your code below
df_cleaned = df.dropna(subset=["name"])
df_cleaned["age"] = df_cleaned["age"].fillna(df_cleaned["age"].median())
df_cleaned["salary"] = df_cleaned["salary"].fillna(df_cleaned["salary"].mean())
print("DataFrame after Cleaning Missing Values:\n", df_cleaned)
print("Missing Values per Column after Cleaning:\n", df_cleaned.isna().sum())


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Remove Duplicates & Clean Text
# Given:
#   users = pd.DataFrame({
#       "email": [" A@GMAIL.COM ", "b@gmail.com", "a@gmail.com", "  C@GMAIL.COM"],
#       "plan": ["pro", "free", "pro", "PRO "],
#   })
# 1. Strip spaces and lowercase `"email"`
# 2. Strip spaces and uppercase `"plan"`
# 3. Drop duplicate rows (notice " A@GMAIL.COM " and "a@gmail.com" become identical after cleaning!)
print("\n--- Exercise 3: Clean Text & Deduplicate ---")
# TODO: Write your code below
users = pd.DataFrame({
    "email": [" A@GMAIL.COM ", "b@gmail.com", "a@gmail.com", "  C@GMAIL.COM"],
    "plan": ["pro", "free", "pro", "PRO "],
})
users["email"] = users["email"].str.strip().str.lower()
users["plan"] = users["plan"].str.strip().str.upper()
users = users.drop_duplicates()
print("DataFrame after Cleaning Text & Deduplicating:\n", users)


# Exercise 4: Fix Broken Numeric Column (`errors="coerce"`)
# Given:
#   orders = pd.DataFrame({
#       "item": ["Keyboard", "Mouse", "Monitor", "Cable"],
#       "price": ["1500", "N/A", "12000", "error"],
#   })
# Convert `"price"` to numeric using `pd.to_numeric(..., errors="coerce")`,
# fill invalid/NaN prices with `0.0`, and calculate total revenue!
print("\n--- Exercise 4: Safe Numeric Parsing ---")
# TODO: Write your code below
orders = pd.DataFrame({
    "item": ["Keyboard", "Mouse", "Monitor", "Cable"],
    "price": ["1500", "N/A", "12000", "error"],
})
orders["price"] = pd.to_numeric(orders["price"], errors="coerce").fillna(0.0)
total_revenue = orders["price"].sum()
print("DataFrame after Fixing Numeric Column:\n", orders)
print("Total Revenue:", total_revenue)


# Exercise 5: Rename Columns & Reset Index
# Rename `orders` columns from `{"item": "product_name", "price": "unit_price_inr"}`,
# keep only rows where `unit_price_inr > 0`, reset index (`reset_index(drop=True)`),
# and print the final clean DataFrame.
print("\n--- Exercise 5: Filter, Rename & Reset Index ---")
# TODO: Write your code below
orders = orders.rename(columns={"item": "product_name", "price": "unit_price_inr"})
orders = orders[orders["unit_price_inr"] > 0]
orders = orders.reset_index(drop=True)
print("DataFrame after Filtering, Renaming & Resetting Index:\n", orders)
