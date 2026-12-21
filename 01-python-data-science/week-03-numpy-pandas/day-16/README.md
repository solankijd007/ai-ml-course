# Day 16 — Pandas Series, DataFrames, CSV & Excel

- **Date:** 2026-12-21
- **Phase:** Month 1 — Week 3: Data Handling (NumPy & Pandas)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. `pd.Series` (1D labeled column) vs `pd.DataFrame` (2D labeled table — SQL/Excel table jaisa!)
2. Creating DataFrames from dictionaries
3. Reading & saving **CSV** (`pd.read_csv`, `df.to_csv(index=False)`) and **Excel** (`pd.read_excel`, `df.to_excel(index=False)`)
4. First 5 inspection commands on any new dataset: `.head()`, `.shape`, `.columns`, `.info()`, `.describe()`
5. Selecting columns & rows: `df["col"]`, `df[["c1", "c2"]]`, `.loc[]` (label-based) vs `.iloc[]` (index-based)
6. **Mini Project 16:** Dataset Explorer & CSV-to-Excel Exporter (`day16.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Series & DataFrame (`import pandas as pd`)
- **Series:** Ek single column with index labels.
- **DataFrame:** Poori 2D table (multiple columns, har column ek Series hota hai).

```python
import pandas as pd

data = {
    "name": ["Jagdish", "Priya", "Rahul", "Neha"],
    "role": ["AI Eng", "ML Eng", "Backend", "Data Sci"],
    "salary": [85000, 95000, 70000, 90000],
}

df = pd.DataFrame(data)
print(df)
```

---

### 2. Every ML Engineer's First 5 Inspection Commands
Jab bhi koi naya dataset mile, sabse pehle ye 5 lines run karein:
```python
print(df.head(3))     # First 3 rows (default 5)
print(df.shape)       # (rows, columns)
print(df.columns)     # Column names
print(df.info())      # Data types + missing values check
print(df.describe())  # Numeric columns ke count, mean, std, min, max
```

---

### 3. Selecting Columns & Rows (`loc` vs `iloc`)
```python
# Single column -> Series return karta hai
names = df["name"]

# Multiple columns -> DataFrame return karta hai (double brackets!)
subset = df[["name", "salary"]]

# .iloc -> Integer position se row/col (0-indexed)
print(df.iloc[0])          # First row
print(df.iloc[0:2, 0:2])   # First 2 rows, first 2 cols

# .loc -> Label/Condition se selection
print(df.loc[0, "salary"]) # Row index 0 ka "salary"
```

---

### 4. Reading & Writing CSV / Excel
```python
# Save without extra index column (`index=False` bahut important!)
df.to_csv("employees.csv", index=False)
df.to_excel("employees.xlsx", index=False)

# Read back
df_csv = pd.read_csv("employees.csv")
df_xlsx = pd.read_excel("employees.xlsx")
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — DataFrame creation, `.info()`, `.describe()`, `.loc`/`.iloc`, CSV/Excel practice
2. [`day16.py`](./day16.py) — Mini Project 16: Automated Dataset Inspector & CSV/Excel Converter
3. [`exercises.py`](./exercises.py) — 5 Pandas Basics Exercises
4. [`quiz.md`](./quiz.md) — Day 16 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
