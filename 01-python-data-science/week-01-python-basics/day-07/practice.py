"""Day 07 — Week 1 Quick Warm-up (Mixed Concepts Revision).

Run:
    python practice.py
"""

# Warm-up 1: *args (tuple) vs **kwargs (dict)
def inspect_args(*args, **kwargs):
    print("args type:", type(args), "->", args)
    print("kwargs type:", type(kwargs), "->", kwargs)


inspect_args(10, 20, model="gpt-4o-mini", temp=0.2)


# Warm-up 2: List comprehension + dict.get()
logs = ["rag", "llm", "rag", "agent", "llm", "rag"]
counts: dict[str, int] = {}
for item in logs:
    counts[item] = counts.get(item, 0) + 1
frequent = [k for k, v in counts.items() if v >= 2]
print("Counts:", counts)
print("Frequent (>=2):", frequent)


# Warm-up 3: Safe division function with try/except
def safe_divide(a: float, b: float) -> float | None:
    try:
        return a / b
    except ZeroDivisionError:
        return None


print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))
