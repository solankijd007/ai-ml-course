# Day 18 — Filtering, Grouping (`groupby`), Sorting & Merging (Pandas)

- **Date:** 2026-12-22
- **Phase:** Month 1 — Week 3: Data Handling (NumPy & Pandas)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. Multi-condition filtering (`&`, `|`, `.isin()`, `.between()`) — SQL `WHERE` jaisa!
2. Sorting rows (`sort_values`) & counting categories (`value_counts()`)
3. **Grouping & Aggregating:** `df.groupby("col").agg(...)` — SQL `GROUP BY` jaisa!
4. Merging two DataFrames: `pd.merge(df1, df2, on="id", how="inner/left")` — SQL `JOIN` jaisa!
5. Applying custom logic: `.apply(lambda ...)`
6. **Mini Project 18:** Sales & Customer Insights Engine (`day18.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. SQL vs Pandas Cheat Sheet (Aapke PostgreSQL Experience ke liye!)
| SQL | Pandas |
| :--- | :--- |
| `WHERE city = 'Mumbai' AND spend > 2000` | `df[(df["city"] == "Mumbai") & (df["spend"] > 2000)]` |
| `WHERE city IN ('Mumbai', 'Delhi')` | `df[df["city"].isin(["Mumbai", "Delhi"])]` |
| `ORDER BY spend DESC` | `df.sort_values("spend", ascending=False)` |
| `SELECT city, COUNT(*) FROM t GROUP BY city` | `df["city"].value_counts()` |
| `SELECT cat, SUM(rev), AVG(rev) GROUP BY cat` | `df.groupby("cat")["rev"].agg(["sum", "mean"])` |
| `SELECT * FROM orders JOIN users ON ...` | `pd.merge(orders, users, on="user_id", how="left")` |

> **Important Rule:** Pandas filtering me multiple conditions ke beech **`&`** (`and`), **`|`** (`or`), aur **`~`** (`not`) use hota hai — aur har condition ko parentheses **`(...)`** me wrap karna compulsory hai!

---

### 2. Multi-Condition Filtering & Sorting
```python
# City Mumbai ya Delhi ho AND spend >= 2000 ho
filtered = df[df["city"].isin(["Mumbai", "Delhi"]) & (df["spend"] >= 2000)]

# Sort by spend descending, phir name ascending
sorted_df = filtered.sort_values(by=["spend", "name"], ascending=[False, True])
```

---

### 3. `groupby()` + `.agg()` (Data Analysis & Business Reports ka Heart!)
```python
# Har category ki total sales aur average price
summary = (
    df.groupby("category")
    .agg(
        total_revenue=("revenue", "sum"),
        avg_revenue=("revenue", "mean"),
        orders_count=("order_id", "count"),
    )
    .sort_values("total_revenue", ascending=False)
)
print(summary)
```

---

### 4. Merging Two Tables (`pd.merge()`)
```python
merged = pd.merge(orders_df, customers_df, on="customer_id", how="left")
```
- `how="inner"`: Sirf matching IDs dono tables me
- `how="left"`: Left table ki saari rows + right se matching info

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — Filtering (`&`, `|`, `isin`), `sort_values`, `value_counts`, `groupby`, `pd.merge` practice
2. [`day18.py`](./day18.py) — Mini Project 18: Orders + Customers Business Insights Engine
3. [`exercises.py`](./exercises.py) — 5 Pandas Analysis Exercises
4. [`quiz.md`](./quiz.md) — Day 18 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
