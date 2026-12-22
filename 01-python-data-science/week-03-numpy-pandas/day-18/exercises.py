"""Day 18 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""
import pandas as pd

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Multi-Condition Filtering
# Given:
#   models = pd.DataFrame({
#       "name": ["GPT-4o-mini", "Gemini-Flash", "Claude-Sonnet", "Llama-3-8B", "Mistral-7B"],
#       "provider": ["OpenAI", "Google", "Anthropic", "Meta", "Mistral"],
#       "accuracy": [0.89, 0.91, 0.93, 0.81, 0.78],
#       "cost_per_1m": [0.15, 0.10, 3.00, 0.05, 0.04],
#   })
# Filter models where `accuracy >= 0.85` AND `cost_per_1m <= 0.50`.
# Print the filtered DataFrame sorted by `accuracy` descending!
print("--- Exercise 1: Filter & Sort LLMs ---")
# TODO: Write your code below
models = pd.DataFrame({
    "name": ["GPT-4o-mini", "Gemini-Flash", "Claude-Sonnet", "Llama-3-8B", "Mistral-7B"],
    "provider": ["OpenAI", "Google", "Anthropic", "Meta", "Mistral"],
    "accuracy": [0.89, 0.91, 0.93, 0.81, 0.78],
    "cost_per_1m": [0.15, 0.10, 3.00, 0.05, 0.04],
})
filtered_models = models[(models["accuracy"] >= 0.85) & (models["cost_per_1m"] <= 0.50)].sort_values("accuracy", ascending=False)
print("Filtered Models (Accuracy >= 0.85 AND Cost <= 0.50) sorted by Accuracy descending:\n", filtered_models)


# Exercise 2: Category Counts (`value_counts`) & `.isin()`
# Given `tickets = pd.DataFrame({"priority": ["High", "Low", "High", "Medium", "High", "Low"]})`:
#   1. Print counts per priority using `.value_counts()`
#   2. Filter rows where priority is in `["High", "Medium"]` using `.isin()`
print("\n--- Exercise 2: Value Counts & isin ---")
# TODO: Write your code below
tickets = pd.DataFrame({"priority": ["High", "Low", "High", "Medium", "High", "Low"]})
print("Value Counts per Priority:\n", tickets["priority"].value_counts())
filtered_tickets = tickets[tickets["priority"].isin(["High", "Medium"])]
print("Filtered Tickets (High or Medium Priority):\n", filtered_tickets)


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Sales GroupBy & Multiple Aggregations
# Given:
#   sales = pd.DataFrame({
#       "region": ["West", "North", "West", "South", "North", "West"],
#       "product": ["Laptop", "Mouse", "Monitor", "Laptop", "Laptop", "Mouse"],
#       "revenue": [65000, 1200, 18000, 62000, 64000, 1500],
#   })
# Group by `"region"` and compute:
#   - `total_revenue` (sum)
#   - `avg_revenue` (mean)
#   - `order_count` (count)
# Sort by `total_revenue` descending.
print("\n--- Exercise 3: Regional Sales GroupBy ---")
# TODO: Write your code below
sales = pd.DataFrame({
    "region": ["West", "North", "West", "South", "North", "West"],
    "product": ["Laptop", "Mouse", "Monitor", "Laptop", "Laptop", "Mouse"],
    "revenue": [65000, 1200, 18000, 62000, 64000, 1500],
})
regional_sales = sales.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    avg_revenue=("revenue", "mean"),
    order_count=("revenue", "count")
).sort_values("total_revenue", ascending=False)
print("Regional Sales Statistics:\n", regional_sales)


# Exercise 4: Merge Users & Usage Logs (`pd.merge`)
# Given:
#   users = pd.DataFrame({"user_id": [1, 2, 3], "name": ["Jagdish", "Priya", "Aman"]})
#   logs = pd.DataFrame({"user_id": [1, 1, 2], "tokens": [1200, 800, 1500]})
# Merge `users` and `logs` with `how="left"`, fill missing `tokens` with `0`,
# and group by `"name"` to get total tokens per user!
print("\n--- Exercise 4: Left Merge + GroupBy ---")
# TODO: Write your code below
users = pd.DataFrame({"user_id": [1, 2, 3], "name": ["Jagdish", "Priya", "Aman"]})
logs = pd.DataFrame({"user_id": [1, 1, 2], "tokens": [1200, 800, 1500]})
merged_logs = pd.merge(users, logs, on="user_id", how="left").fillna({"tokens": 0})
total_tokens_per_user = merged_logs.groupby("name")["tokens"].sum()
print("Merged Logs with Total Tokens per User:\n", merged_logs)
print("Total Tokens per User:\n", total_tokens_per_user)



# Exercise 5: Feature Engineering with `.apply(lambda ...)`
# Using the `sales` DataFrame from Exercise 3:
# Add a new column `"deal_size"`:
#   - `"Large"` if `revenue >= 50000`
#   - `"Medium"` if `revenue >= 10000`
#   - `"Small"` otherwise
# Use `.apply(lambda r: ...)` and print the updated DataFrame!
print("\n--- Exercise 5: Deal Size Feature Engineering ---")
# TODO: Write your code below
sales["deal_size"] = sales["revenue"].apply(lambda x: "Large" if x >= 50000 else "Medium" if x >= 10000 else "Small")
print("Updated Sales DataFrame with Deal Sizes:\n", sales)
