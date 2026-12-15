# Day 04 — Sets and Dictionaries

- **Date:** 2026-12-15
- **Phase:** Month 1 — Python + Data Science Foundation (`Week 1`)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. **Sets (`{}`):** unique values, removing duplicates, `add()`, `remove()`, `union()`, `intersection()`, `difference()`
2. **Dictionaries (`{key: value}`):** creating, accessing safely with `.get()`, updating, deleting (`pop`)
3. Looping through dictionaries: `.keys()`, `.values()`, `.items()`
4. Nested dictionaries & list of dicts (JSON / LLM API response structure!)
5. **Mini Project 04:** Personal Expense Tracker (`day04.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Sets (`{}`) — Unique Unordered Collection
Set me **duplicate values allow nahi hoti**. Order fixed nahi hota aur indexing (`s[0]`) nahi hoti.

```python
tags = {"python", "ai", "ml", "python", "ai"}
print(tags)                # {'python', 'ai', 'ml'} (duplicates automatically removed!)

# List se duplicates hatane ki sabse popular trick:
raw_emails = ["a@x.com", "b@x.com", "a@x.com"]
unique_emails = list(set(raw_emails))

# Methods
tags.add("rag")            # item add
tags.discard("ml")         # remove (error nahi deta agar item na ho)

# Set Operations (Job skills match karne me bahut useful!)
job_skills = {"Python", "SQL", "FastAPI", "Docker", "PyTorch"}
my_skills = {"Python", "SQL", "TypeScript", "React"}

print("Matching:", job_skills & my_skills)   # intersection: {'Python', 'SQL'}
print("Missing :", job_skills - my_skills)   # difference: {'FastAPI', 'Docker', 'PyTorch'}
print("All     :", job_skills | my_skills)   # union
```

> **Important:** Empty set banane ke liye `set()` likhte hain, `{}` nahi! `{}` se **empty dictionary** banti hai.

---

### 2. Dictionaries (`{key: value}`) — Key-Value Pairs (JSON jaisa!)
JavaScript ke Object / JSON ki tarah Python me `dict` hota hai. OpenAI/Gemini API responses aur database records Python me `dict` format me aate hain.

```python
model_config = {
    "model": "gpt-4o-mini",
    "temperature": 0.2,
    "max_tokens": 500,
    "stream": True,
}

# Access values
print(model_config["model"])                   # 'gpt-4o-mini'
print(model_config.get("timeout", 30))         # 30 (safe! KeyError nahi aata)

# Add / Update / Delete
model_config["temperature"] = 0.7              # update
model_config["top_p"] = 0.9                    # add new key
removed = model_config.pop("stream")           # remove key & get value

# Check if key exists
if "model" in model_config:
    print("Model is configured!")
```

---

### 3. Looping Through a Dictionary

```python
scores = {"Maths": 85, "Science": 90, "English": 78}

for subject in scores:                         # keys only
    print(subject)

for mark in scores.values():                   # values only
    print(mark)

for subject, mark in scores.items():           # key + value (sabse zyada use hota hai!)
    print(f"{subject}: {mark}")
```

---

### 4. Nested Dictionaries & List of Dicts (API / DB Records)

```python
api_response = {
    "id": "resp_101",
    "model": "gemini-2.5-flash",
    "usage": {
        "input_tokens": 120,
        "output_tokens": 85,
    },
    "tags": ["rag", "chatbot"],
}

print(api_response["usage"]["output_tokens"])  # 85
print(api_response["tags"][0])                 # 'rag'
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — Sets, Dictionaries, `.get()`, `.items()`, aur nested dicts practice
2. [`day04.py`](./day04.py) — Mini Project 04: Personal Expense Tracker
3. [`exercises.py`](./exercises.py) — 5 Practice Exercises
4. [`quiz.md`](./quiz.md) — Day 4 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
