# Day 15 — NumPy Arrays & Vectorized Operations

- **Date:** 2026-12-20
- **Phase:** Month 1 — Week 3: Data Handling (NumPy & Pandas)
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. Why NumPy? (`ndarray` vs Python `list` — speed, memory, vectorization)
2. Creating arrays: `np.array()`, `np.zeros()`, `np.ones()`, `np.arange()`, `np.linspace()`
3. Array properties: `.shape`, `.ndim`, `.dtype`, `.size`
4. Indexing, 2D matrix slicing, and `.reshape()`
5. **Vectorized Math & Boolean Filtering:** `arr * 2`, `arr[arr > 0.8]`, `np.mean()`, `np.sum()`, `np.std()`, `axis=0` vs `axis=1`
6. **Mini Project 15:** NumPy Cosine Similarity & Vector Search Engine (`day15.py` — RAG ka core math!)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. NumPy Array (`import numpy as np`) kya hai?
Python `list` slow hoti hai aur uspar `[1, 2, 3] * 2` karne par list repeat hoti hai (`[1, 2, 3, 1, 2, 3]`), multiply nahi!
NumPy **C-speed** par kaam karta hai aur **vectorized math** (bina `for` loop ke poori array par math) support karta hai. PyTorch tensors, Pandas DataFrames, aur Scikit-learn sabhi NumPy ke upar bane hain.

```python
import numpy as np

scores = np.array([70, 80, 90, 60])
print(scores + 5)          # [75 85 95 65] (bina loop ke!)
print(scores * 2)          # [140 160 180 120]
print(scores.shape)        # (4,)
print(scores.dtype)        # int64
```

---

### 2. Array Creation Helpers & 2D Matrices (Tables / Images!)
ML me datasets 2D matrices `(rows, columns)` hote hain:

```python
zeros = np.zeros((2, 3))         # 2x3 matrix of 0.0
ones = np.ones((3, 2))           # 3x2 matrix of 1.0
seq = np.arange(0, 10, 2)        # [0 2 4 6 8]
lin = np.linspace(0, 1, 5)       # [0.   0.25 0.5  0.75 1.  ]

matrix = np.array([
    [85, 90, 78],   # Student 1
    [72, 88, 95],   # Student 2
])
print(matrix.shape)              # (2, 3) -> 2 rows, 3 cols
print(matrix[0, 1])              # 90 (row 0, col 1)
print(matrix[:, 2])              # [78 95] (saari rows ka col 2!)
```

---

### 3. `axis=0` vs `axis=1` (Bahut Zaroori!)
- **`axis=0`:** Column-wise (upar se niche ↓ har column ka mean/sum)
- **`axis=1`:** Row-wise (left se right → har row ka mean/sum)

```python
print(np.mean(matrix, axis=0))   # Har subject ka average -> [78.5 89.0 86.5]
print(np.mean(matrix, axis=1))   # Har student ka average -> [84.33 85.0]
```

---

### 4. Boolean Filtering & Dot Product (RAG Embeddings!)
```python
accs = np.array([0.62, 0.91, 0.78, 0.85])
print(accs[accs >= 0.80])        # [0.91 0.85] (1 line me filter!)

# Dot product & Cosine Similarity (Vector DB search ka formula!)
v1 = np.array([1.0, 2.0, 3.0])
v2 = np.array([1.0, 2.0, 2.0])
dot = np.dot(v1, v2)
cos_sim = dot / (np.linalg.norm(v1) * np.linalg.norm(v2))
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — NumPy arrays, shapes, slicing, `axis=0/1`, boolean filtering practice
2. [`day15.py`](./day15.py) — Mini Project 15: Vector Search with NumPy Cosine Similarity (RAG foundation!)
3. [`exercises.py`](./exercises.py) — 5 NumPy Practice Exercises
4. [`quiz.md`](./quiz.md) — Day 15 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
