# Day 18 — Progress Test (8 Questions | 1 Mark Each)

Attempt all questions yourself first before checking answers.

---

### Questions

**Q1. Pandas me do conditions (`age > 20` AND `city == "Pune"`) filter karne ka sahi syntax kaunsa hai?**
- A. `df[df["age"] > 20 and df["city"] == "Pune"]`
- B. `df[(df["age"] > 20) & (df["city"] == "Pune")]`
- C. `df[df["age"] > 20 && df["city"] == "Pune"]`
- D. `df.filter("age > 20 AND city == 'Pune'")`

**Q2. DataFrame ko `"revenue"` column par descending (bade se chhota) sort karne ke liye kya likhte hain?**
- A. `df.sort_values("revenue", ascending=False)`
- B. `df.sort_values("revenue", reverse=True)`
- C. `df.order_by("revenue", desc=True)`
- D. `df.sort("revenue")`

**Q3. Kisi column me har unique category kitni baar aayi hai, ye turant count karne ka method kaunsa hai?**
- A. `df["col"].count_each()`
- B. `df["col"].value_counts()`
- C. `df["col"].unique()`
- D. `df["col"].sum()`

**Q4. SQL ke `GROUP BY` ke equivalent Pandas me kya use hota hai?**
- A. `df.group("col")`
- B. `df.groupby("col")`
- C. `df.aggregate_by("col")`
- D. `df.cluster("col")`

**Q5. Do DataFrames `orders` aur `users` ko `"user_id"` par join karne ka sahi function kaunsa hai?**
- A. `pd.join(orders, users, on="user_id")`
- B. `pd.merge(orders, users, on="user_id")`
- C. `orders.append(users)`
- D. `pd.combine(orders, users)`

**Q6. `pd.merge(left_df, right_df, on="id", how="left")` me agar `left_df` ki kisi row ka match `right_df` me na mile, toh kya hota hai?**
- A. Wo row delete ho jaati hai
- B. Error aata hai
- C. Left ki row rehti hai aur right ke columns me `NaN` aa jaata hai
- D. `0` fill ho jaata hai

**Q7. `df[df["city"].isin(["Mumbai", "Surat"])]` kya karta hai?**
- A. Sirf `"Mumbai"` ya `"Surat"` wali rows rakhta hai
- B. `"Mumbai"` aur `"Surat"` wali rows delete karta hai
- C. Dono cities ko merge karta hai
- D. Error deta hai

**Q8. Column ki har value par custom Python function/lambda lagane ke liye kaunsa method use hota hai?**
- A. `.map_each()`
- B. `.apply()`
- C. `.run()`
- D. `.execute()`

---

### My Answers
- Q1: B
- Q2: A
- Q3: B
- Q4: B
- Q5: B
- Q6: C
- Q7: A
- Q8: B

**Score:** `8 / 8`
