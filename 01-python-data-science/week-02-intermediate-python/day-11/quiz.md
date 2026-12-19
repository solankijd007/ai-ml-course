# Day 11 — Progress Test (8 Questions | 1 Mark Each)

Attempt all questions yourself first before checking answers.

---

### Questions

**Q1. `lambda` function ka sahi syntax kaunsa hai?**
- A. `lambda (x) => x + 1`
- B. `lambda x: x + 1`
- C. `def lambda x: return x + 1`
- D. `lambda x: return x + 1`

**Q2. `list(map(lambda x: x + 10, [1, 2, 3]))` ka output kya hoga?**
- A. `[1, 2, 3]`
- B. `[11, 12, 13]`
- C. `[True, True, True]`
- D. Error

**Q3. `list(filter(lambda x: x > 5, [2, 6, 4, 9]))` ka output kya hoga?**
- A. `[False, True, False, True]`
- B. `[2, 4]`
- C. `[6, 9]`
- D. `[6]`

**Q4. Agar hum `map(lambda x: x * 2, [1, 2, 3])` ko directly print karein bina `list(...)` lagaye, toh kya dikhega?**
- A. `[2, 4, 6]`
- B. `<map object at 0x...>`
- C. `(2, 4, 6)`
- D. `None`

**Q5. `sorted(items, key=lambda x: x["score"], reverse=True)` kis order me sort karega?**
- A. Lowest score se highest score (Ascending)
- B. Highest score se lowest score (Descending)
- C. Alphabetical order
- D. Random order

**Q6. `lambda` function ke andar kitne expressions ho sakte hain?**
- A. Multiple statements aur loops
- B. Sirf ek single expression
- C. Sirf `if` without `else`
- D. Koi limit nahi

**Q7. `sorted()` aur `list.sort()` me main difference kya hai?**
- A. `sorted()` nayi sorted list return karta hai (original safe rehta hai); `.sort()` original list ko in-place modify karta hai
- B. `.sort()` nayi list return karta hai
- C. `sorted()` sirf strings par chalta hai
- D. Koi difference nahi

**Q8. Niche diye code ka output kya hoga?**
```python
pairs = [("b", 2), ("a", 5), ("c", 1)]
print(sorted(pairs, key=lambda p: p[1])[0])
```
- A. `("b", 2)`
- B. `("a", 5)`
- C. `("c", 1)`
- D. Error

---

### My Answers
- Q1: B
- Q2: B
- Q3: A (currect --> C)
- Q4: B
- Q5: B
- Q6: B
- Q7: A
- Q8: C

**Score:** `7 / 8`
