"""Day 18 — Pandas Filtering, GroupBy, Sorting & Merging: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""
import pandas as pd

# 1. Multi-condition Filtering (&, |, .isin())
# TODO: Import pandas as pd
# Create a DataFrame of 5 employees (name, city, dept, salary)
# Filter rows where city is in ["Mumbai", "Pune"] AND salary >= 70000
employees = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie", "David", "Eve"],
    "city": ["Mumbai", "Pune", "Mumbai", "Delhi", "Pune"],
    "dept": ["IT", "HR", "IT", "Finance", "HR"],
    "salary": [80000, 60000, 90000, 70000, 65000]
})
filtered_employees = employees[(employees["city"].isin(["Mumbai", "Pune"])) & (employees["salary"] >= 70000)]
print("Filtered Employees (City in ['Mumbai', 'Pune'] AND Salary >= 70000):\n", filtered_employees)


# 2. Sorting & Value Counts
# TODO: Sort employees by salary descending (`sort_values(..., ascending=False)`)
# Print count of employees per city using `value_counts()`
employees = employees.sort_values("salary", ascending=False)
print("Employees sorted by salary (descending):\n", employees)
print("Count of employees per city:\n", employees["city"].value_counts())


# 3. GroupBy & Aggregations (.groupby().agg())
# TODO: Group by `dept` and calculate total salary, average salary, and employee count
dept_stats = employees.groupby("dept").agg({
    "salary": ["sum", "mean"],
    "name": "count"
})
print("Department-wise Statistics:\n", dept_stats)


# 4. Merging Two DataFrames (`pd.merge`)
# TODO: Create `projects = pd.DataFrame({"dept": ["AI", "Backend"], "lead": ["Jagdish", "Rahul"]})`
# Merge employees with projects on "dept" using how="left"
projects = pd.DataFrame({
    "dept": ["AI", "Backend", "IT", "HR", "Finance"],
    "lead": ["Jagdish", "Rahul", "Sneha", "Priya", "Vikram"]
})
merged_df = pd.merge(employees, projects, on="dept", how="left")
print("Merged DataFrame (Employees with Project Leads):\n", merged_df)


# 5. `.apply(lambda ...)` for Custom Column Logic
# TODO: Add a column `band` ("Senior" if salary >= 85000 else "Mid") using `.apply(lambda ...)`
employees["band"] = employees["salary"].apply(lambda x: "Senior" if x >= 85000 else "Mid")
print("Employees with Band Column:\n", employees)
