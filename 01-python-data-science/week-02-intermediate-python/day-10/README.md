# Day 10 — JSON and CSV Handling

- **Date:** 2026-12-18
- **Phase:** Month 1 — Week 2: Intermediate Python
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. **JSON (`json` module):** `dumps()`, `loads()`, `dump()`, `load()` (vs JS `JSON.stringify` & `JSON.parse`)
2. Handling `json.JSONDecodeError` safely (crucial for LLM structured JSON outputs!)
3. **CSV (`csv` module):** `csv.reader`, `csv.DictReader`, `csv.DictWriter` (`newline=""`)
4. **Mini Project 10:** CSV-to-JSON Dataset Converter & Analyzer (`day10.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. JSON in Python (`import json`)
LLMs (OpenAI, Gemini), REST APIs, aur configs sabhi **JSON** use karte hain.

| JavaScript | Python (`import json`) | Kaam |
| :--- | :--- | :--- |
| `JSON.stringify(obj)` | `json.dumps(data, indent=2)` | Python dict/list → **JSON string** |
| `JSON.parse(str)` | `json.loads(json_str)` | **JSON string** → Python dict/list |
| *(File write)* | `json.dump(data, file, indent=2)` | Python dict/list → **`.json` file** |
| *(File read)* | `json.load(file)` | **`.json` file** → Python dict/list |

> **Yaad rakhne ki trick:** `s` matlab **string** (`dumps`, `loads`). Bina `s` matlab **file** (`dump`, `load`).

```python
import json

payload = {"model": "gpt-4o-mini", "temperature": 0.2, "tools": ["search", "calc"]}

# Dict -> JSON string
json_text = json.dumps(payload, indent=2)
print(json_text)

# JSON string -> Dict (safely!)
try:
    parsed = json.loads(json_text)
    print("Model:", parsed["model"])
except json.JSONDecodeError:
    print("Invalid JSON returned!")
```

---

### 2. CSV in Python (`import csv`)
Machine Learning datasets aksar `.csv` format me milte hain (Month 1 Week 3 me Pandas seekhne se pehle Python ke built-in `csv` module ka base samajhna bahut helpful hai).

**Reading CSV with `csv.DictReader` (Recommended — column name se access!):**
```python
import csv

with open("students.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Note: CSV se har value string aati hai!
        print(row["name"], int(row["marks"]))
```

**Writing CSV with `csv.DictWriter`:**
```python
import csv

rows = [
    {"name": "Jagdish", "marks": 88},
    {"name": "Priya", "marks": 94},
]

with open("students.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerows(rows)
```
> **Rule:** CSV file write karte waqt `newline=""` pass karna zaroori hai, warna extra blank lines aa jaati hain.

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — `json` aur `csv` ke saare methods type karke practice karein
2. [`day10.py`](./day10.py) — Mini Project 10: CSV Dataset Reader + JSON Summary Exporter
3. [`exercises.py`](./exercises.py) — 5 Practice Exercises
4. [`quiz.md`](./quiz.md) — Day 10 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
