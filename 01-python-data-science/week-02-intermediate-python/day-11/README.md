# Day 11 — Lambda, Map, Filter, and Sorted

- **Date:** 2026-12-18
- **Phase:** Month 1 — Week 2: Intermediate Python
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. **`lambda` functions** (anonymous one-line functions — JS arrow functions `(x) => ...` jaisi!)
2. **`map(func, iterable)`** — transform every item (returns lazy iterator → wrap in `list(...)`)
3. **`filter(func, iterable)`** — keep only items where `func` returns `True`
4. **`sorted(items, key=lambda ...)`** — sort lists of tuples/dicts by any field (RAG top-k chunks, ML leaderboards!)
5. **Mini Project 11:** RAG Chunk & Model Leaderboard Ranker (`day11.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. `lambda` Function (One-Line Anonymous Function)
JavaScript me `(x) => x * 2` likhte hain; Python me **`lambda x: x * 2`** likhte hain. Isme `return` keyword nahi likhte — expression ka result automatically return hota hai.

```python
# Normal function:
def square(x):
    return x * x

# Same in lambda:
square = lambda x: x * x
print(square(5))                  # 25

# Multiple arguments:
add = lambda a, b: a + b
print(add(10, 20))                # 30
```

> **AI/ML Connection:** Next week Pandas me `df["price"].apply(lambda p: p * 1.18)` aur sorting me `key=lambda x: x["score"]` bahut use hoga!

---

### 2. `map(function, iterable)`
Har element par function apply karta hai (JavaScript ke `arr.map(...)` jaisa). Python me `map()` ek **iterator** return karta hai, isliye output dekhne ke liye `list(...)` lagate hain:

```python
prices = [100, 200, 300]
with_gst = list(map(lambda p: round(p * 1.18, 2), prices))
print(with_gst)                   # [118.0, 236.0, 354.0]

raw_prompts = ["  hello ", " RAG "]
clean = list(map(lambda s: s.strip().lower(), raw_prompts))
print(clean)                      # ['hello', 'rag']
```

---

### 3. `filter(function, iterable)`
Sirf unhi items ko rakhta hai jinke liye function `True` return kare (JS `arr.filter(...)` jaisa):

```python
scores = [0.45, 0.88, 0.92, 0.61, 0.81]
high_scores = list(filter(lambda s: s >= 0.80, scores))
print(high_scores)                # [0.88, 0.92, 0.81]
```

*(Note: Python me `map`/`filter` ke alawa list comprehension `[s for s in scores if s >= 0.80]` bhi popular hai — dono aane chahiye!)*

---

### 4. `sorted(..., key=lambda ...)` (Most Useful in AI Engineering!)
RAG me retrieved document chunks ko **similarity score** ke hisab se sort karna ho, ya ML models ko **accuracy** ke hisab se rank karna ho:

```python
chunks = [
    {"doc": "policy.pdf", "score": 0.71},
    {"doc": "faq.pdf", "score": 0.94},
    {"doc": "guide.pdf", "score": 0.83},
]

# Highest score first (reverse=True)
top_chunks = sorted(chunks, key=lambda c: c["score"], reverse=True)
print(top_chunks[0])              # {'doc': 'faq.pdf', 'score': 0.94}
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — `lambda`, `map`, `filter`, `sorted` type karke test karein
2. [`day11.py`](./day11.py) — Mini Project 11: RAG Document Ranker & Model Filter
3. [`exercises.py`](./exercises.py) — 5 Practice Exercises
4. [`quiz.md`](./quiz.md) — Day 11 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
