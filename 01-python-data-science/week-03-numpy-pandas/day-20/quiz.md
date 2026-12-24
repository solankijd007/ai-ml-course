# Day 20 — Progress Test (8 Questions | 1 Mark Each)

Attempt all questions yourself first before checking answers.

---

### Questions

**Q1. String dates (`"2026-12-23"`) ko Pandas datetime me convert karne ka sahi function kaunsa hai?**
- A. `pd.date_parse()`
- B. `pd.to_datetime()`
- C. `pd.str_to_date()`
- D. `df.as_date()`

**Q2. Datetime column `df["date"]` se month number nikalne ka sahi syntax kaunsa hai?**
- A. `df["date"].month`
- B. `df["date"].dt.month`
- C. `df["date"].get_month()`
- D. `month(df["date"])`

**Q3. `"Yes"` aur `"No"` wali column ko `1` aur `0` me badalne ke liye sabse clean method kaunsa hai?**
- A. `df["col"].map({"Yes": 1, "No": 0})`
- B. `df["col"].int()`
- C. `df["col"].sum()`
- D. `df["col"].sort_values()`

**Q4. Unordered categories (`"Mumbai"`, `"Delhi"`, `"Pune"`) ko alag-alag `0/1` columns me convert karne ko kya kehte hain?**
- A. Normalization
- B. One-Hot Encoding (`pd.get_dummies`)
- C. Deduplication
- D. Correlation

**Q5. ML models me text columns ko numbers me encode karna kyun zaroori hota hai?**
- A. Taaki CSV file chhoti ho jaye
- B. Kyunki ML algorithms mathematical equations (numbers/matrices) par kaam karte hain, raw text par nahi
- C. Sirf charts banane ke liye
- D. Pandas text store nahi kar sakta

**Q6. `pd.get_dummies(df, columns=["city"], dtype=int)` me `dtype=int` kyun pass karte hain?**
- A. Taaki values `True`/`False` ke bajay `1`/`0` integers me aayein
- B. Taaki sirf 1 column bane
- C. Taaki missing values delete ho jayein
- D. Error rokne ke liye

**Q7. `df["order_date"].dt.strftime("%Y-%m")` kya output deta hai?**
- A. Sirf day number
- B. `"2026-12"` jaisa Year-Month string (monthly grouping ke liye ideal!)
- C. Total seconds
- D. Boolean True/False

**Q8. Ordinal categories (`"Low"`, `"Medium"`, `"High"`) ke liye kaunsi encoding zyada appropriate hoti hai jisme order preserve rahe?**
- A. Random numbers
- B. `.map({"Low": 0, "Medium": 1, "High": 2})`
- C. `dropna()`
- D. `std()`

---

### My Answers
- Q1:
- Q2:
- Q3:
- Q4:
- Q5:
- Q6:
- Q7:
- Q8:

**Score:** ` / 8`
