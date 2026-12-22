# Day 17 — Progress Test (8 Questions | 1 Mark Each)

Attempt all questions yourself first before checking answers.

---

### Questions

**Q1. DataFrame ke har column me kitne missing values (`NaN`) hain, ye check karne ka sahi code kaunsa hai?**
- A. `df.missing()`
- B. `df.isna().sum()`
- C. `df.count_nan()`
- D. `df.describe()`

**Q2. Numeric column ke missing values ko median se fill karne ka sahi tarika kaunsa hai?**
- A. `df["age"] = df["age"].fillna(df["age"].median())`
- B. `df["age"] = df["age"].dropna()`
- C. `df["age"] = df["age"].replace_zero()`
- D. `df["age"].mean()`

**Q3. Duplicate rows remove karne ka Pandas method kaunsa hai?**
- A. `df.remove_duplicates()`
- B. `df.unique()`
- C. `df.drop_duplicates()`
- D. `df.clean()`

**Q4. `"1500"`, `"N/A"`, `"error"` wali column ko float me convert karte waqt invalid values ko `NaN` banane ke liye kya pass karte hain?**
- A. `pd.to_numeric(col, errors="ignore")`
- B. `pd.to_numeric(col, errors="coerce")`
- C. `col.astype(float)`
- D. `int(col)`

**Q5. Text column `df["city"]` ke extra spaces hatane aur Title Case karne ka vectorized syntax kaunsa hai?**
- A. `df["city"].strip().title()`
- B. `df["city"].str.strip().str.title()`
- C. `strip(df["city"])`
- D. `df["city"].clean()`

**Q6. Sirf un rows ko drop karne ke liye jahan `"user_id"` missing hai (baaki columns ke missing hone par nahi), kya likhte hain?**
- A. `df.dropna()`
- B. `df.dropna(subset=["user_id"])`
- C. `df.drop("user_id")`
- D. `df.fillna("user_id")`

**Q7. Rows filter ya drop karne ke baad index `0, 1, 2...` dubara clean sequence me karne ke liye kya call karte hain?**
- A. `df.reindex_zero()`
- B. `df.reset_index(drop=True)`
- C. `df.sort_index()`
- D. `df.head()`

**Q8. Column ka naam `"Old Name"` se `"new_name"` badalne ka sahi syntax kaunsa hai?**
- A. `df.rename(columns={"Old Name": "new_name"})`
- B. `df.change_col("Old Name", "new_name")`
- C. `df.columns["Old Name"] = "new_name"`
- D. `df.replace("Old Name", "new_name")`

---

### My Answers
- Q1: B
- Q2: A
- Q3: C
- Q4: B
- Q5: B
- Q6: B
- Q7: B
- Q8: A

**Score:** `8 / 8`
