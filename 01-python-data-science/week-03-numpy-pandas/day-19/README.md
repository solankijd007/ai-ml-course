# Day 19 — Basic Statistics & Exploratory Data Analysis (EDA)

- **Date:** 2026-12-22
- **Phase:** Month 1 — Week 3: Data Handling (NumPy & Pandas)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. **Mean, Median, Mode:** Average vs middle value vs most frequent value (and why Median beats Mean when outliers exist!)
2. **Spread:** Variance (`var`), Standard Deviation (`std`), Min/Max, Quartiles (`quantile(0.25, 0.50, 0.75)`)
3. **Outlier Detection (IQR Method):** `IQR = Q3 - Q1` (`[Q1 - 1.5*IQR, Q3 + 1.5*IQR]`)
4. **Correlation (`df.corr(numeric_only=True)`):** Do features ek saath kaise move karte hain (`+1` to `-1`)
5. **Pivot Tables (`pd.pivot_table`):** 2D summary matrix banana
6. **Mini Project 19:** Automated EDA & Outlier Detector (`day19.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Mean vs Median vs Mode
Suppose 5 salaries hain: `[30k, 35k, 40k, 45k, 500k]`:
- **Mean (Average):** `130k` — ek single `500k` outlier ne average ko distort kar diya!
- **Median (Middle value):** `40k` — outlier se affect nahi hota! Isi liye salaries ya house prices me **Median** use karte hain.
- **Mode:** Sabse zyada baar aane wali value (categorical data ke missing values fill karne ke kaam aata hai).

```python
import pandas as pd

s = pd.Series([30000, 35000, 40000, 45000, 500000])
print("Mean  :", s.mean())
print("Median:", s.median())
print("Std   :", s.std())     # Data mean se kitna spread/bikhra hua hai
```

---

### 2. Quantiles & IQR Outlier Detection
- `Q1 = s.quantile(0.25)` (25th percentile)
- `Q3 = s.quantile(0.75)` (75th percentile)
- `IQR = Q3 - Q1`
- **Outliers:** Values jo `< Q1 - 1.5 * IQR` ya `> Q3 + 1.5 * IQR` hon!

---

### 3. Correlation (`df.corr(numeric_only=True)`)
ML feature selection me bahut kaam aata hai:
- `+1.0`: Strong positive relation (e.g., `tenure_months` badhega toh `total_spend` badhega)
- `0.0`: No linear relation
- `-1.0`: Strong negative relation (e.g., `discount` badhega toh `churn` kam hoga)

---

### 4. Pivot Table (`pd.pivot_table`)
```python
pivot = pd.pivot_table(
    df,
    values="revenue",
    index="city",
    columns="category",
    aggfunc="sum",
    fill_value=0,
)
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — Mean/Median/Mode, Std, Quantiles, IQR, Correlation, Pivot Table practice
2. [`day19.py`](./day19.py) — Mini Project 19: Automated EDA & Outlier Inspector
3. [`exercises.py`](./exercises.py) — 5 Statistics & EDA Exercises
4. [`quiz.md`](./quiz.md) — Day 19 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
