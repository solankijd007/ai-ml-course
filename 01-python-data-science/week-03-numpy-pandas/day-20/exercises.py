"""Day 20 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Parse Dates & Extract Weekday
# Given `events = pd.DataFrame({"event": ["Launch", "Demo", "Review"], "date": ["2026-12-01", "2026-12-06", "2026-12-15"]})`:
#   1. Convert `"date"` using `pd.to_datetime()`
#   2. Add `"month"` (number) and `"weekday"` (`.dt.day_name()`) columns
print("--- Exercise 1: Date Extraction ---")
# TODO: Write your code below


# Exercise 2: Binary Target Encoding (`.map()`)
# Given `customers = pd.DataFrame({"id": [1, 2, 3, 4], "churn": ["Yes", "No", "No", "Yes"]})`:
# Convert `"churn"` into `1` (`"Yes"`) and `0` (`"No"`), then calculate the churn rate (`mean() * 100`)!
print("\n--- Exercise 2: Binary Target Encoding ---")
# TODO: Write your code below


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Monthly Sales Trend
# Given:
#   sales = pd.DataFrame({
#       "date": ["2026-01-05", "2026-01-20", "2026-02-11", "2026-02-25", "2026-03-08"],
#       "revenue": [10000, 15000, 22000, 8000, 31000],
#   })
# Convert `"date"` to datetime, extract `"year_month"` (`%Y-%m`),
# and group by `"year_month"` to print total monthly revenue sorted chronologically.
print("\n--- Exercise 3: Monthly Sales Trend ---")
# TODO: Write your code below


# Exercise 4: One-Hot Encoding (`pd.get_dummies`)
# Given:
#   users = pd.DataFrame({
#       "age": [24, 31, 29, 35],
#       "city": ["Surat", "Mumbai", "Delhi", "Surat"],
#       "spend": [1200, 4500, 3100, 1800],
#   })
# One-hot encode `"city"` with `dtype=int` and print the resulting numeric DataFrame.
print("\n--- Exercise 4: One-Hot Encoding ---")
# TODO: Write your code below


# Exercise 5: Complete ML Feature Table Prep
# Given:
#   leads = pd.DataFrame({
#       "signup_date": ["2026-10-01", "2026-10-15", "2026-11-02"],
#       "source": ["LinkedIn", "Google", "Referral"],
#       "experience_level": ["Junior", "Senior", "Mid"],
#       "hired": ["No", "Yes", "Yes"],
#   })
# Prepare an ML-ready numeric DataFrame by:
#   1. Extracting `signup_month` from `signup_date` (then dropping `signup_date`)
#   2. Ordinal-encoding `experience_level` (`Junior: 0, Mid: 1, Senior: 2`)
#   3. Binary-encoding `hired` (`Yes: 1, No: 0`)
#   4. One-hot encoding `source` (`dtype=int`)
print("\n--- Exercise 5: Full ML Feature Prep ---")
# TODO: Write your code below
