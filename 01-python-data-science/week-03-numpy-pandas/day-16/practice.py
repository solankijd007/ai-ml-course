"""Day 16 — Pandas Series, DataFrames, CSV & Excel: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""
import pandas as pd
from pathlib import Path

# 1. Create a pd.Series and a pd.DataFrame from a dict
# TODO: Import pandas as pd
# Create a DataFrame of 4 AI tools with columns: ["tool", "category", "stars_k"]
data = {
    "tool": ["ChatGPT", "Claude", "Gemini", "Bard"],
    "category": ["Language Model", "Language Model", "Language Model", "Language Model"],
    "stars_k": [100, 80, 60, 40]
}
df = pd.DataFrame(data)


# 2. Inspect DataFrame (.head(), .shape, .columns, .info(), .describe())
# TODO: Print shape, columns, info(), and describe()
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Info:")
df.info()
print("Describe:")
df.describe()

# 3. Column Selection & Adding a New Computed Column
# TODO: Select single column ["tool"], multiple columns [["tool", "stars_k"]]
# Add a new column `is_popular` = df["stars_k"] > 50
tool_column = df["tool"]
multiple_columns = df[["tool", "stars_k"]]
df["is_popular"] = df["stars_k"] > 50

# 4. Row Selection with .iloc[] and .loc[]
# TODO: Print first 2 rows using .iloc[0:2], and a specific cell using .loc[0, "tool"]
df_first_two_rows = df.iloc[0:2]
specific_cell = df.loc[0, "tool"]
print("First 2 rows:")
print(df_first_two_rows)
print("Specific cell:")
print(specific_cell)


# 5. Save & Read CSV and Excel (index=False!)
# TODO: Save to "tools.csv" and "tools.xlsx" inside Path(__file__).parent, then read both back


df.to_csv(Path(__file__).parent / "tools.csv", index=False)
df.to_excel(Path(__file__).parent / "tools.xlsx", index=False)

df_read_csv = pd.read_csv(Path(__file__).parent / "tools.csv")
print("Read CSV:")
print(df_read_csv)
df_read_excel = pd.read_excel(Path(__file__).parent / "tools.xlsx")
print("Read Excel:")
print(df_read_excel)
