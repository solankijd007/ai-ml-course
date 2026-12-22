"""Day 18 — Pandas Filtering, GroupBy, Sorting & Merging: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Multi-condition Filtering (&, |, .isin())
# TODO: Import pandas as pd
# Create a DataFrame of 5 employees (name, city, dept, salary)
# Filter rows where city is in ["Mumbai", "Pune"] AND salary >= 70000


# 2. Sorting & Value Counts
# TODO: Sort employees by salary descending (`sort_values(..., ascending=False)`)
# Print count of employees per city using `value_counts()`


# 3. GroupBy & Aggregations (.groupby().agg())
# TODO: Group by `dept` and calculate total salary, average salary, and employee count


# 4. Merging Two DataFrames (`pd.merge`)
# TODO: Create `projects = pd.DataFrame({"dept": ["AI", "Backend"], "lead": ["Jagdish", "Rahul"]})`
# Merge employees with projects on "dept" using how="left"


# 5. `.apply(lambda ...)` for Custom Column Logic
# TODO: Add a column `band` ("Senior" if salary >= 85000 else "Mid") using `.apply(lambda ...)`
