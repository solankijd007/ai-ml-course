# Day 17 — Data Cleaning & Missing Values (Pandas)

- **Date:** 2026-12-22
- **Phase:** Month 1 — Week 3: Data Handling (NumPy & Pandas)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. Detecting missing values: `df.isna().sum()` / `df.isnull().sum()`
2. Dropping vs Filling missing values: `dropna()` vs `fillna(mean / median / "Unknown")`
3. Finding & removing duplicate rows: `df.duplicated().sum()` & `df.drop_duplicates()`
4. Fixing data types & messy strings: `pd.to_numeric(..., errors="coerce")`, `pd.to_datetime(...)`, `.str.strip().str.title()`
5. Renaming columns cleanly: `df.rename(columns={...})`
6. **Mini Project 17:** Messy Sales CSV Cleaner (`day17.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

Real-world datasets kabhi clean nahi hote — missing values (`NaN`), duplicate rows, extra spaces (`" mumbai "`), aur invalid strings (`"N/A"`, `"abc"`) bhare hote hain. ML model train karne se pehle **80% time data cleaning** me jaata hai!

### 1. Missing Values Check Karna (`NaN` / `None`)
```python
import pandas as pd

print(df.isna().sum())          # Har column me kitne missing values hain
print(df.isna().sum().sum())    # Poori table me total missing values
```

---

### 2. `dropna()` vs `fillna()` (Modern Pandas 2/3 Style)
- **`dropna()`:** Missing rows hata deta hai (sirf tab use karein jab missing rows bahut kam hon).
- **`fillna()`:** Missing values ko fill karta hai (numeric → `mean()`/`median()`, text → `"Unknown"`/`mode()`).

```python
# Drop rows jahan critical column ("customer_id") missing ho
df = df.dropna(subset=["customer_id"])

# Numeric missing values ko median ya mean se fill karein (assign back — no inplace=True!)
df["age"] = df["age"].fillna(df["age"].median())

# Category / text missing values fill karein
df["city"] = df["city"].fillna("Unknown")
```

---

### 3. Duplicates & Messy Strings Clean Karna
```python
print("Duplicates:", df.duplicated().sum())
df = df.drop_duplicates()

# String columns par vectorized cleaning (`.str`)
df["city"] = df["city"].str.strip().str.title()
```

---

### 4. Broken Numbers & Dates Fix Karna (`errors="coerce"`)
Agar kisi numeric column me `"invalid"` ya `"N/A"` likha aa jaye, toh `astype(float)` crash ho jayega. **`pd.to_numeric(..., errors="coerce")`** invalid text ko safely `NaN` bana deta hai!

```python
df["price"] = pd.to_numeric(df["price"], errors="coerce")
df["price"] = df["price"].fillna(df["price"].mean())

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — `isna()`, `fillna()`, `drop_duplicates()`, `.str`, `pd.to_numeric` practice
2. [`day17.py`](./day17.py) — Mini Project 17: Messy E-Commerce Sales Cleaner
3. [`exercises.py`](./exercises.py) — 5 Data Cleaning Exercises
4. [`quiz.md`](./quiz.md) — Day 17 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
