"""Day 11 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Lambda Calculations
# 1. Write a lambda `square` that returns x ** 2
# 2. Write a lambda `is_passing` that returns True if score >= 40 else False
# Test both with sample values.
print("--- Exercise 1: Lambda Calculations ---")
# TODO: Write your code below


# Exercise 2: Normalize Text List using `map()`
# Given raw_names = ["  jagdish ", " PRIYA", "rahul  "]
# Use `list(map(lambda ..., raw_names))` to strip spaces and convert to Title Case.
print("\n--- Exercise 2: Normalize Names with map() ---")
raw_names = ["  jagdish ", " PRIYA", "rahul  "]
# TODO: Write your code below


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Filter Expensive API Calls using `filter()`
# Given api_calls = [
#     {"endpoint": "/chat", "latency_ms": 420},
#     {"endpoint": "/health", "latency_ms": 15},
#     {"endpoint": "/rag", "latency_ms": 1250},
#     {"endpoint": "/embed", "latency_ms": 610},
# ]
# Use `filter()` to keep only slow endpoints where `latency_ms > 500`.
print("\n--- Exercise 3: Filter Slow API Calls ---")
api_calls = [
    {"endpoint": "/chat", "latency_ms": 420},
    {"endpoint": "/health", "latency_ms": 15},
    {"endpoint": "/rag", "latency_ms": 1250},
    {"endpoint": "/embed", "latency_ms": 610},
]
# TODO: Write your code below


# Exercise 4: Sort Products by Revenue (`sorted` + `lambda`)
# Given products = [
#     {"name": "Keyboard", "price": 1500, "qty": 10},
#     {"name": "Mouse", "price": 600, "qty": 30},
#     {"name": "Monitor", "price": 12000, "qty": 4},
# ]
# Sort `products` in descending order of total revenue (`price * qty`) using `sorted(..., key=lambda ...)`.
print("\n--- Exercise 4: Sort Products by Revenue ---")
products = [
    {"name": "Keyboard", "price": 1500, "qty": 10},
    {"name": "Mouse", "price": 600, "qty": 30},
    {"name": "Monitor", "price": 12000, "qty": 4},
]
# TODO: Write your code below


# Exercise 5: Pipeline — Filter + Sort + Map
# Given students = [("Jagdish", 88), ("Aman", 35), ("Priya", 94), ("Neha", 76)]
# 1. Filter students with score >= 40
# 2. Sort passing students by score descending
# 3. Use `map()` to format each as "<Name> (<Score>%)"
print("\n--- Exercise 5: Filter + Sort + Map Pipeline ---")
students = [("Jagdish", 88), ("Aman", 35), ("Priya", 94), ("Neha", 76)]
# TODO: Write your code below
