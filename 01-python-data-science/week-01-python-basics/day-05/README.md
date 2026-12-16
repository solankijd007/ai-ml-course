# Day 05 — Functions and Arguments

- **Date:** 2026-12-15
- **Phase:** Month 1 — Python + Data Science Foundation (`Week 1`)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. Defining functions (`def`), parameters vs arguments
2. `return` vs `print()`, returning multiple values
3. Positional, keyword, and default arguments (`model="gpt-4o-mini", temperature=0.7`)
4. `*args` (variable positional arguments) and `**kwargs` (variable keyword arguments)
5. Local vs Global scope, type hints, and docstrings
6. **Mini Project 05:** Modular Calculator (`day05.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Function kya hota hai? (`def`)
Reusable code block jo ek specific task karta hai. JavaScript me `function greet(name) {}` hota hai; Python me `def greet(name):`.

```python
def greet(name):
    print(f"Welcome to AI Engineering, {name}!")

greet("Jagdish")
```

---

### 2. `return` vs `print()` (Bahut Zaroori Difference!)
- `print()` sirf screen par text dikhata hai (`None` return hota hai).
- `return` function ke bahar **value wapas bhejta hai**, taaki aap us value ko variable me store ya aage use kar sakein.

```python
def calculate_accuracy(correct, total):
    if total == 0:
        return 0.0
    return (correct / total) * 100

acc = calculate_accuracy(85, 100)
print(f"Accuracy: {acc:.2f}%")
```

**Returning Multiple Values (Tuple ke form me):**
```python
def get_min_max(numbers):
    return min(numbers), max(numbers)

low, high = get_min_max([45, 92, 68, 81])
print(f"Min: {low}, Max: {high}")
```

---

### 3. Default & Keyword Arguments
LLM APIs aur ML libraries (Scikit-learn, OpenAI SDK) me default & keyword arguments har jagah use hote hain:

```python
def call_llm(prompt, model="gpt-4o-mini", temperature=0.2):
    return f"Model={model} | Temp={temperature} | Prompt='{prompt}'"

# Default values use hongi
print(call_llm("Explain RAG"))

# Keyword arguments (order matter nahi karta, readable rehta hai)
print(call_llm(temperature=0.8, prompt="Write a poem", model="gemini-2.5-flash"))
```

> **Rule:** Function definition me default parameters hamesha non-default parameters ke **baad** aate hain.

---

### 4. `*args` aur `**kwargs`
- **`*args`**: Jitne chahein positional arguments pass karein — Python unhe **tuple** bana deta hai.
- **`**kwargs`**: Jitne chahein keyword arguments pass karein — Python unhe **dictionary** bana deta hai.

```python
def sum_all(*args):
    return sum(args)

print(sum_all(10, 20, 30, 40))   # 100

def build_config(**kwargs):
    for key, val in kwargs.items():
        print(f"{key} = {val}")

build_config(model="claude-3.5", max_tokens=500, stream=True)
```

---

### 5. Local vs Global Scope + Type Hints

```python
app_name = "AI Assistant"   # Global variable

def show_info(user: str) -> str:
    """Return a formatted greeting for the user."""
    role = "Developer"      # Local variable (sirf function ke andar valid)
    return f"{user} ({role}) -> {app_name}"
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — Functions, `return`, defaults, `*args`, `**kwargs` practice
2. [`day05.py`](./day05.py) — Mini Project 05: Modular Calculator
3. [`exercises.py`](./exercises.py) — 5 Practice Exercises
4. [`quiz.md`](./quiz.md) — Day 5 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
