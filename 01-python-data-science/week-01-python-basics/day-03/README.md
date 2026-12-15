# Day 03 — Strings, Lists, and Tuples

- **Date:** 2026-12-15
- **Phase:** Month 1 — Python + Data Science Foundation (`Week 1`)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. String indexing, slicing, and common string methods (`strip`, `lower`, `upper`, `replace`, `split`, `join`)
2. Lists (`[]`): creation, indexing, slicing, mutability
3. List methods (`append`, `insert`, `remove`, `pop`, `sort`, `len`, `sum`, `min`, `max`)
4. Tuples (`()`): immutable collections & unpacking
5. **Mini Project 03:** Student Marks Management System (`day03.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Strings & String Methods (Text Cleaning — LLM/NLP me bahut useful!)
AI/NLP me sabse pehle text clean karna padta hai. Python strings **immutable** hoti hain (method naya string return karta hai, original change nahi hota).

```python
text = "  Hello AI World!  "

print(text.strip())            # "Hello AI World!" (extra spaces hatata hai)
print(text.strip().lower())    # "hello ai world!"
print(text.strip().upper())    # "HELLO AI WORLD!"
print(text.replace("AI", "ML"))# "  Hello ML World!  "

# split() -> string ko list me todta hai
sentence = "Python NumPy Pandas PyTorch"
words = sentence.split(" ")
print(words)                   # ['Python', 'NumPy', 'Pandas', 'PyTorch']

# join() -> list ko wapas string banata hai
joined = ", ".join(words)
print(joined)                  # "Python, NumPy, Pandas, PyTorch"
```

**Indexing & Slicing (`[start:stop:step]`):**
```python
word = "PYTHON"
print(word[0])     # 'P' (first character)
print(word[-1])    # 'N' (last character)
print(word[0:4])   # 'PYTH' (0, 1, 2, 3)
print(word[::-1])  # 'NOHTYP' (reverse string)
```

---

### 2. Lists (`[]`) — Mutable Ordered Collection
List JavaScript ke Array jaisi hoti hai. Isme items add, remove, aur modify kar sakte hain (**mutable**).

```python
marks = [78, 85, 92, 64]

print(marks[0])        # 78 (first item)
print(marks[-1])       # 64 (last item)
print(marks[1:3])      # [85, 92] (slicing)

# Modify item
marks[0] = 80

# Common List Methods
marks.append(95)       # end me add karta hai
marks.insert(1, 88)    # index 1 par insert karta hai
marks.remove(64)       # value 64 remove karta hai
last_item = marks.pop()# last item remove karke return karta hai

# Built-in functions (Data Analysis me har din use honge!)
print(len(marks))      # total count
print(sum(marks))      # total sum
print(max(marks))      # highest value
print(min(marks))      # lowest value
```

**Sorting:**
```python
scores = [85, 62, 94, 78]
scores.sort()                 # ascending (original list change hoti hai)
scores.sort(reverse=True)     # descending
```

---

### 3. Tuples (`()`) — Immutable Ordered Collection
Tuple list jaisa hi hota hai, bas **immutable** hota hai (ek baar ban gaya toh values change nahi kar sakte). Fixed data jaise coordinates, RGB colors, image shape `(224, 224, 3)`, ya DB config ke liye use hota hai.

```python
image_shape = (224, 224, 3)
print(image_shape[0])   # 224

# Tuple Unpacking (bahut clean Python feature!)
height, width, channels = image_shape
print(f"H={height}, W={width}, C={channels}")

# image_shape[0] = 256  # TypeError! Tuple modify nahi ho sakta
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — Strings, Lists, aur Tuples khud type karke test karein
2. [`day03.py`](./day03.py) — Mini Project 03: Student Marks Management System
3. [`exercises.py`](./exercises.py) — 5 Practice Exercises
4. [`quiz.md`](./quiz.md) — Day 3 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
