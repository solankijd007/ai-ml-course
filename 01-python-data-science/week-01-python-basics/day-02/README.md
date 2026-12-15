# Day 02 — Python Conditions and Loops

- **Date:** 2026-12-15
- **Phase:** Month 1 — Python + Data Science Foundation (`Week 1`)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. Indentation rules (Python vs JavaScript)
2. Comparison operators (`==`, `!=`, `>`, `<`, `>=`, `<=`)
3. Conditional statements (`if`, `elif`, `else` & one-line ternary)
4. Logical (`and`, `or`, `not`) & Membership (`in`, `not in`) operators
5. `for` loops & `range(start, stop, step)`
6. `while` loops & avoiding infinite loops
7. Loop control (`break`, `continue`)
8. **Mini Project 02:** Multi-Student Grade Analyzer (`day02.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Indentation (Code Block Rule)
JavaScript me `{ }` curly braces block banate hain. Python me **colon (`:`)** ke baad **4 spaces indentation** se block banta hai.
```python
score = 85
if score >= 80:
    print("Good model!")      # if ke andar (4 spaces)
    print("Ready to deploy")  # if ke andar
print("Done")                 # if ke bahar
```
Agar indentation galat hui toh `IndentationError` aata hai.

---

### 2. Comparison Operators
Do values compare karne par hamesha **Boolean (`True` / `False`)** milta hai:

| Operator | Meaning | Example (`accuracy = 0.85`) | Result |
| :--- | :--- | :--- | :--- |
| `==` | Equal to | `accuracy == 0.85` | `True` |
| `!=` | Not equal to | `accuracy != 0.90` | `True` |
| `>` | Greater than | `accuracy > 0.80` | `True` |
| `<` | Less than | `accuracy < 0.80` | `False` |
| `>=` | Greater or equal | `accuracy >= 0.85` | `True` |
| `<=` | Less or equal | `accuracy <= 0.80` | `False` |

---

### 3. `if`, `elif`, `else` (Decision Making)
Jab multiple conditions check karni hon tab `elif` (JavaScript ke `else if` jaisa) use hota hai:
```python
marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade: A+")
elif marks >= 75:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 40:
    print("Grade: C")
else:
    print("Grade: F (Fail)")
```
**One-line `if-else` (Ternary Expression):**
```python
status = "PASS" if marks >= 40 else "FAIL"
```

---

### 4. Logical & Membership Operators

| JavaScript | Python | Meaning |
| :--- | :--- | :--- |
| `&&` | `and` | Dono conditions `True` honi chahiye |
| `\|\|` | `or` | Koi bhi ek condition `True` ho toh chalega |
| `!` | `not` | `True` ko `False` aur `False` ko `True` karta hai |

```python
python_done = True
attendance = 82

if python_done and attendance >= 75:
    print("Eligible for ML Project")

# Membership check (in / not in)
skills = ["Python", "SQL", "FastAPI"]
if "Python" in skills:
    print("Primary AI skill found!")
```

---

### 5. `for` Loop & `range()`
Jab aapko **fixed count** ya kisi **list/sequence** par iterate karna ho:
- `range(5)` → `0, 1, 2, 3, 4` (`5` include **nahi** hota)
- `range(1, 6)` → `1, 2, 3, 4, 5`
- `range(2, 11, 2)` → `2, 4, 6, 8, 10` (step = `2`)

```python
# Training epochs simulation
for epoch in range(1, 6):
    print(f"Training Epoch {epoch}/5...")

# Loop over a list
tools = ["Python", "NumPy", "Pandas", "PyTorch"]
for tool in tools:
    print(f"Learning: {tool}")
```

---

### 6. `while` Loop
Jab tak condition `True` rahegi, loop chalta rahega. Counter update karna zaroori hai, warna infinite loop ban jayega:
```python
epoch = 1
while epoch <= 3:
    print(f"Running epoch {epoch}")
    epoch += 1   # Same as: epoch = epoch + 1
```

---

### 7. `break` and `continue`
- **`break`:** Loop ko turant stop karke bahar aa jaata hai.
- **`continue`:** Sirf current iteration skip karta hai aur next iteration par chala jaata hai.

```python
for num in range(1, 11):
    if num == 5:
        continue  # 5 skip hoga
    if num == 8:
        break     # 8 par loop band
    print(num)
# Output: 1, 2, 3, 4, 6, 7
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — Concepts 1–6 khud type karke test karein
2. [`day02.py`](./day02.py) — Mini Project 02: Multi-Student Grade Analyzer
3. [`exercises.py`](./exercises.py) — 5 Practice Exercises (solve yourself)
4. [`quiz.md`](./quiz.md) — Day 2 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein

## ⏱️ 4-Hour Timetable
- [ ] **60 min:** Upar diye saare concepts & examples samajhna
- [ ] **60 min:** `practice.py` me saare examples khud type aur run karna
- [ ] **60 min:** Mini Project 02 (`day02.py`) run karke logic samajhna / modify karna
- [ ] **30 min:** `exercises.py` (Exercises 1–5) bina solution dekhe solve karna
- [ ] **30 min:** `quiz.md`, `notes.md`, aur `notes/tech-vocabulary.md` update karna
