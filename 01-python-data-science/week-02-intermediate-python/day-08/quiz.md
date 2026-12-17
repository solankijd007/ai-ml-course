# Day 08 — Progress Test (8 Questions | 1 Mark Each)

Attempt all questions yourself first before checking answers.

---

### Questions

**Q1. Python me class ke andar constructor method ka naam kya hota hai?**
- A. `constructor`
- B. `__init__`
- C. `__new_obj__`
- D. `init`

**Q2. Class ke har instance method ka pehla parameter by convention kya hota hai?**
- A. `this`
- B. `me`
- C. `self`
- D. `obj`

**Q3. `class Dog(Animal):` syntax ka kya matlab hai?**
- A. `Animal` class `Dog` se inherit kar rahi hai
- B. `Dog` class `Animal` se inherit kar rahi hai
- C. Dono unrelated classes hain
- D. Error aayega

**Q4. Child class ke `__init__` ke andar parent class ka `__init__` call karne ke liye kya use hota hai?**
- A. `parent().__init__()`
- B. `base().__init__()`
- C. `super().__init__()`
- D. `self.parent()`

**Q5. `print(my_object)` karne par readable string dikhane ke liye kaunsa special method define karte hain?**
- A. `__print__`
- B. `__str__`
- C. `__text__`
- D. `__show__`

**Q6. Jab child class parent ke method ko apne tarike se dobara likhti hai, toh use kya kehte hain?**
- A. Method Overloading
- B. Method Overriding
- C. Encapsulation
- D. Unpacking

**Q7. Class attribute aur Instance attribute me kya difference hai?**
- A. Class attribute sabhi objects me shared hota hai; instance attribute har object ka alag hota hai
- B. Instance attribute shared hota hai
- C. Dono bilkul same hote hain
- D. Class attribute change nahi ho sakta

**Q8. Niche diye code ka output kya hoga?**
```python
class Counter:
    def __init__(self):
        self.count = 0

    def inc(self):
        self.count += 1

c = Counter()
c.inc()
c.inc()
print(c.count)
```
- A. `0`
- B. `1`
- C. `2`
- D. Error

---

### My Answers
- Q1: B
- Q2: C
- Q3: B
- Q4: C
- Q5: B
- Q6: B
- Q7: A
- Q8: C

**Score:** `8 / 8`
