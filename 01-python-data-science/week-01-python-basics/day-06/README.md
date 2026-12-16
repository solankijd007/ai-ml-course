# Day 06 — List Comprehension, Exception Handling, and File I/O

- **Date:** 2026-12-16
- **Phase:** Month 1 — Python + Data Science Foundation (`Week 1`)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. **List Comprehension** (and brief Dict Comprehension) — concise, Pythonic data transformations
2. **Exception Handling (`try`, `except`, `else`, `finally`)** — preventing crashes on invalid input, missing files, or API errors
3. **File Reading & Writing (`with open(...)`)** — `"r"`, `"w"`, `"a"` modes + `encoding="utf-8"`
4. **Mini Project 06:** File-Backed Study & Expense Logger (`day06.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. List Comprehension (Short & Fast Loops)
Normal `for` loop se ek nayi list banane ko 1 line me likhne ka Pythonic tarika:

```python
# Normal loop:
squares = []
for x in range(1, 6):
    squares.append(x * x)

# List comprehension:
squares = [x * x for x in range(1, 6)]          # [1, 4, 9, 16, 25]

# Condition ke saath filtering:
scores = [0.62, 0.91, 0.78, 0.85, 0.94]
passed = [s for s in scores if s >= 0.80]        # [0.91, 0.85, 0.94]

# Text cleaning in 1 line (NLP/RAG preprocessing!):
raw_docs = ["  Hello AI  ", "  RAG Pipeline "]
clean_docs = [doc.strip().lower() for doc in raw_docs]
```

**Dict Comprehension (Bonus):**
```python
names = ["rag", "llm"]
lengths = {name: len(name) for name in names}    # {'rag': 3, 'llm': 3}
```

---

### 2. Exception Handling (`try` / `except` / `else` / `finally`)
Jab runtime par error aaye (jaise user `"abc"` ko `int()` me convert kare, `0` se divide kare, ya missing file open kare), toh program crash hone se bachane ke liye `try/except` use hota hai.

```python
try:
    num = int(input("Enter a number: "))
    result = 100 / num
except ValueError:
    print("Error: Please enter a valid integer!")
except ZeroDivisionError:
    print("Error: Cannot divide by zero!")
else:
    # Sirf tab chalta hai jab koi error na aaye
    print(f"Result: {result:.2f}")
finally:
    # Hamesha chalta hai (cleanup ke liye)
    print("Execution finished.")
```

> **AI Engineering Use:** OpenAI/Gemini API calls me network timeout, rate limits, ya invalid JSON handle karne ke liye `try/except` har production app me lagta hai.

---

### 3. File Reading & Writing (`with open(...)`)
`with` statement (**Context Manager**) file ko use karne ke baad **automatically close** kar deta hai.

| Mode | Meaning |
| :--- | :--- |
| `"r"` | Read existing file (`FileNotFoundError` if missing) |
| `"w"` | Write (creates new file or **overwrites** existing content!) |
| `"a"` | Append (adds new content at the end without deleting old data) |

```python
# Write to a file
with open("notes_sample.txt", "w", encoding="utf-8") as f:
    f.write("Day 06: Learning File I/O\n")

# Append to a file
with open("notes_sample.txt", "a", encoding="utf-8") as f:
    f.write("Python is awesome for AI!\n")

# Read entire file or line-by-line
with open("notes_sample.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — List comprehension, `try/except`, aur file I/O practice
2. [`day06.py`](./day06.py) — Mini Project 06: Persistent Study & Expense Logger
3. [`exercises.py`](./exercises.py) — 5 Practice Exercises
4. [`quiz.md`](./quiz.md) — Day 6 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
