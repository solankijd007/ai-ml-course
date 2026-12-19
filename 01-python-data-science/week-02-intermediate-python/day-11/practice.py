"""Day 11 — Lambda, Map, Filter, and Sorted: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Basic lambda functions
# TODO: Write a lambda `double` (x * 2) and a lambda `calc_cost` (tokens, rate -> (tokens/1000)*rate)
double = lambda x: x * 2
calc_cost = lambda tokens, rate: (tokens / 1000) * rate

print(double(5))  # Should print 10
print(calc_cost(5000, 0.02))  # Should print 0.1


# 2. map() with lambda
# TODO: Convert temps_c = [0, 20, 37, 100] to Fahrenheit using list(map(lambda ...))
temps_c = [0, 20, 37, 100]
temps_f = list(map(lambda c: (c * 9/5) + 32, temps_c))
print(temps_f)  # Should print [32.0, 68.0, 98.6, 212.0]


# 3. filter() with lambda
# TODO: Filter emails = ["a@ai.com", "invalid", "b@ml.com", "test"] keeping only strings with "@"
emails = ["a@ai.com", "invalid", "b@ml.com", "test"]
filtered_emails = list(filter(lambda email: "@" in email, emails))
print(filtered_emails)  # Should print ["a@ai.com", "b@ml.com"]


# 4. sorted() with key=lambda on a list of dicts
# TODO: Sort models = [{"name": "A", "acc": 0.81}, {"name": "B", "acc": 0.93}, {"name": "C", "acc": 0.87}]
# by "acc" descending (reverse=True)
models = [{"name": "A", "acc": 0.81}, {"name": "B", "acc": 0.93}, {"name": "C", "acc": 0.87}]
sorted_models = sorted(models, key=lambda model: model["acc"], reverse=True)
print(sorted_models)  # Should print [{'name': 'B', 'acc': 0.93}, {'name': 'C', 'acc': 0.87}, {'name': 'A', 'acc': 0.81}]


# 5. Combining filter() + sorted() + map()
# TODO: From models above, filter acc >= 0.85, sort descending, and map to just their names
filtered_sorted_names = list(map(lambda model: model["name"], sorted(filter(lambda model: model["acc"] >= 0.85, models), key=lambda model: model["acc"], reverse=True)))
print(filtered_sorted_names)  # Should print ['B', 'C']