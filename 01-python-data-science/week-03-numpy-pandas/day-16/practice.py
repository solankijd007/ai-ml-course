"""Day 16 — Pandas Series, DataFrames, CSV & Excel: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Create a pd.Series and a pd.DataFrame from a dict
# TODO: Import pandas as pd
# Create a DataFrame of 4 AI tools with columns: ["tool", "category", "stars_k"]


# 2. Inspect DataFrame (.head(), .shape, .columns, .info(), .describe())
# TODO: Print shape, columns, info(), and describe()


# 3. Column Selection & Adding a New Computed Column
# TODO: Select single column ["tool"], multiple columns [["tool", "stars_k"]]
# Add a new column `is_popular` = df["stars_k"] > 50


# 4. Row Selection with .iloc[] and .loc[]
# TODO: Print first 2 rows using .iloc[0:2], and a specific cell using .loc[0, "tool"]


# 5. Save & Read CSV and Excel (index=False!)
# TODO: Save to "tools.csv" and "tools.xlsx" inside Path(__file__).parent, then read both back
