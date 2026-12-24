# Day 19 — Progress Test (8 Questions | 1 Mark Each)

Attempt all questions yourself first before checking answers.

---

### Questions

**Q1. Agar kisi salary data me ek bahut bada outlier ho (`[30k, 35k, 40k, 500k]`), toh typical salary samajhne ke liye kaunsa metric zyada reliable hota hai?**
- A. Mean
- B. Median
- C. Max
- D. Sum

**Q2. Standard Deviation (`std`) kya batata hai?**
- A. Data ka sabse chhota number
- B. Values apne mean (average) se kitni faili/spread hui hain
- C. Total rows count
- D. Missing values count

**Q3. IQR (Interquartile Range) ka formula kya hota hai?**
- A. `Max - Min`
- B. `Q3 - Q1` (`75th percentile - 25th percentile`)
- C. `Mean - Median`
- D. `Q2 - Q1`

**Q4. IQR rule ke mutabik upper outlier threshold kya hota hai?**
- A. `Q3 + 1.5 * IQR`
- B. `Q1 + 1.5 * IQR`
- C. `Mean + 2`
- D. `Max - Min`

**Q5. Correlation value `-0.95` kya indicate karti hai?**
- A. Koi relation nahi hai
- B. Strong positive relation
- C. Strong negative (inverse) relation
- D. Calculation error

**Q6. Categorical column ke missing values ko sabse zyada aane wali category se fill karne ke liye kya use karte hain?**
- A. `.mean()`
- B. `.median()`
- C. `.mode()[0]`
- D. `.std()`

**Q7. Pandas me 2D summary table (row = month, column = category) banane ke liye kaunsa function use hota hai?**
- A. `pd.pivot_table(...)`
- B. `pd.merge(...)`
- C. `df.describe()`
- D. `df.isna()`

**Q8. `df.corr(numeric_only=True)` me ek column ka khud ke saath correlation hamesha kitna hota hai?**
- A. `0.0`
- B. `0.5`
- C. `1.0`
- D. `-1.0`

---

### My Answers
- Q1: B
- Q2: B
- Q3: B
- Q4: A
- Q5: C
- Q6: C
- Q7: A
- Q8: C
**Score:** `8 / 8`
