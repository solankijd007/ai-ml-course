"""Day 16 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Build & Inspect a Product DataFrame
# Create a DataFrame with 4 products: columns = ["product", "price", "stock"].
# Print:
#   1. Shape and column names
#   2. Summary statistics using `.describe()`
print("--- Exercise 1: Product DataFrame ---")
# TODO: Write your code below


# Exercise 2: Computed Column & Column Selection
# Using the DataFrame from Exercise 1:
#   1. Add a column `inventory_value` = `price * stock`
#   2. Select and print ONLY `["product", "inventory_value"]`
print("\n--- Exercise 2: Computed Column ---")
# TODO: Write your code below


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: CSV Save & Read (No Extra Index Column!)
# Save your product DataFrame to `BASE_DIR / "products.csv"` with `index=False`.
# Read it back using `pd.read_csv()` and verify the shape & `df.info()`.
print("\n--- Exercise 3: CSV Roundtrip ---")
# TODO: Write your code below


# Exercise 4: `.loc[]` vs `.iloc[]` Selection
# Using the loaded DataFrame:
#   1. Print the 2nd row using `.iloc[1]`
#   2. Print the first 2 rows and first 2 columns using `.iloc[0:2, 0:2]`
#   3. Print the `"price"` of row index `2` using `.loc[2, "price"]`
print("\n--- Exercise 4: loc vs iloc ---")
# TODO: Write your code below


# Exercise 5: Export Report to Excel (`.xlsx`)
# Save the DataFrame to `BASE_DIR / "products_report.xlsx"` with `index=False`.
# Read it back using `pd.read_excel()` and print the total `inventory_value` across all products!
print("\n--- Exercise 5: Excel Export & Read ---")
# TODO: Write your code below
