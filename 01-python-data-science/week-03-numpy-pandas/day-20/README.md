# Day 20 — Date/Time Series & Feature Encoding (Pandas)

- **Date:** 2026-12-23
- **Phase:** Month 1 — Week 3: Data Handling (NumPy & Pandas)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. Parsing date strings with `pd.to_datetime(col, errors="coerce")`
2. Extracting date parts using `.dt` accessor (`.dt.year`, `.dt.month`, `.dt.day_name()`)
3. Grouping by month (`df.groupby("month")["revenue"].sum()`) — Month 1 **Sales Data Analyzer** ke liye essential!
4. **Feature Encoding for ML:**
   - Binary/Ordinal mapping: `df["churned"].map({"Yes": 1, "No": 0})`
   - One-Hot Encoding: `pd.get_dummies(df, columns=["city"], dtype=int)`
5. **Mini Project 20:** Monthly Sales Trend & ML Feature Prep Pipeline (`day20.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. DateTime Parsing & `.dt` Accessor
CSV se dates hamesha strings (`"2026-12-01"`) ke roop me aati hain. Unhe `datetime` bana kar year, month, day nikal sakte hain:

```python
import pandas as pd

df = pd.DataFrame({
    "order_date": ["2026-01-15", "2026-01-22", "2026-02-10"],
    "sales": [1500, 2200, 3100],
})

df["order_date"] = pd.to_datetime(df["order_date"])
df["year"] = df["order_date"].dt.year
df["month"] = df["order_date"].dt.month
df["month_name"] = df["order_date"].dt.strftime("%Y-%m")   # "2026-01", "2026-02"
df["weekday"] = df["order_date"].dt.day_name()             # "Thursday", etc.

monthly = df.groupby("month_name")["sales"].sum()
print(monthly)
```

---

### 2. Feature Encoding (Text → Numbers for Machine Learning!)
ML algorithms (Linear Regression, Random Forest, Neural Networks) text jaise `"Mumbai"` ya `"Yes"` directly samajh nahi paate — unhe **numbers** chahiye:

**A. Binary / Ordinal Mapping (`.map()`):**
```python
df["subscribed"] = df["subscribed"].map({"Yes": 1, "No": 0})
df["plan_level"] = df["plan"].map({"Free": 0, "Pro": 1, "Enterprise": 2})
```

**B. One-Hot Encoding (`pd.get_dummies()`):**
Jab categories ka koi order na ho (jaise `"Mumbai"`, `"Delhi"`, `"Pune"`), tab har city ka alag `0/1` column banate hain:
```python
encoded_df = pd.get_dummies(df, columns=["city"], dtype=int)
```
*(Bonus: `drop_first=True` pass karne par multicollinearity avoid karne ke liye `n - 1` columns bante hain!)*

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — `pd.to_datetime`, `.dt`, monthly `groupby`, `.map()`, aur `pd.get_dummies()` practice
2. [`day20.py`](./day20.py) — Mini Project 20: Monthly Sales & ML Feature Prep Pipeline
3. [`exercises.py`](./exercises.py) — 5 DateTime & Encoding Exercises
4. [`quiz.md`](./quiz.md) — Day 20 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
