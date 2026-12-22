# Day 17 Revision Notes — Data Cleaning & Missing Values

## Aaj Kya Samajh Aaya (2–3 lines)
- 

## Key Syntax & Rules to Remember
- `df.isna().sum()` missing values dikhata hai; `df.duplicated().sum()` duplicates.
- `df["col"] = df["col"].fillna(...)`, `df.dropna(subset=[...])`, `df.drop_duplicates()`.
- `pd.to_numeric(col, errors="coerce")` invalid text ko `NaN` banata hai bina crash hue; `.str.strip().str.title()` text clean karta hai.

## Doubts / Errors Faced
- 
