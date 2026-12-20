# Day 14 — Week 2 Final Assessment Quiz (15 Questions | 1 Mark Each)

Bina purane notes dekhe attempt karein!

---

### Questions

**Q1. Python class me child class se parent class ka constructor call karne ke liye kya likhte hain?**
- A. `parent.__init__()`
- B. `super().__init__()`
- C. `this.__init__()`
- D. `base.init()`

**Q2. `print(obj)` karne par custom string output dikhane ke liye kaunsa dunder method define karte hain?**
- A. `__init__`
- B. `__print__`
- C. `__str__`
- D. `__text__`

**Q3. Agar `helper.py` ko `main.py` ke andar `import helper` kiya jaye, toh `helper.py` ke andar `__name__` ki value kya hogi?**
- A. `"__main__"`
- B. `"main"`
- C. `"helper"`
- D. `None`

**Q4. Project ke saare installed packages ko save aur dusre PC par install karne ke sahi commands kya hain?**
- A. `pip freeze > requirements.txt` aur `pip install -r requirements.txt`
- B. `pip save requirements.txt` aur `pip load requirements.txt`
- C. `pip list > req.json` aur `pip run req.json`
- D. `python -m pip export`

**Q5. Python dict ko formatted JSON string me convert karne ka function kaunsa hai?**
- A. `json.load()`
- B. `json.loads()`
- C. `json.dump()`
- D. `json.dumps()`

**Q6. `csv.DictReader` ke baare me kaunsa statement SAHI hai?**
- A. Har row `list` hoti hai aur numbers `int` me aate hain
- B. Har row `dict` hoti hai aur saari values `str` ke roop me aati hain
- C. Har row `tuple` hoti hai
- D. Sirf numeric CSV files read karta hai

**Q7. Invalid JSON string parse karne par kaunsa error aata hai?**
- A. `KeyError`
- B. `json.JSONDecodeError`
- C. `HTTPError`
- D. `IndentationError`

**Q8. `list(filter(lambda x: x > 10, [5, 12, 8, 20]))` ka output kya hoga?**
- A. `[False, True, False, True]`
- B. `[12, 20]`
- C. `[5, 8]`
- D. `12`

**Q9. `list(map(lambda x: x * 2, [1, 2, 3]))` ka output kya hoga?**
- A. `[2, 4, 6]`
- B. `[1, 2, 3]`
- C. `(2, 4, 6)`
- D. `[True, True, True]`

**Q10. `sorted(models, key=lambda m: m["acc"], reverse=True)` kya karta hai?**
- A. `models` ko `acc` ke hisab se ascending order me sort karta hai
- B. `models` ko `acc` ke hisab se descending order me sort karke nayi list return karta hai
- C. Sirf sabse bada element return karta hai
- D. `models` ko in-place modify karke `None` return karta hai

**Q11. `response.raise_for_status()` kya karta hai?**
- A. Status code print karta hai
- B. 4xx ya 5xx status code aane par `HTTPError` raise karta hai
- C. JSON parse karta hai
- D. Request ko 3 baar retry karta hai

**Q12. HTTP status codes `401` aur `429` ka matlab kya hota hai?**
- A. `401` = Not Found, `429` = Server Crash
- B. `401` = Unauthorized (bad/missing API key), `429` = Too Many Requests (rate limit)
- C. `401` = Created, `429` = OK
- D. Dono success codes hain

**Q13. `async def` function ke andar non-blocking delay dene ke liye kya use karte hain?**
- A. `time.sleep(1)`
- B. `await asyncio.sleep(1)`
- C. `asyncio.wait(1)`
- D. `sleep(1)`

**Q14. Multiple coroutines ko concurrently chalane ke liye kya use hota hai?**
- A. `asyncio.gather(...)`
- B. `asyncio.sync(...)`
- C. `asyncio.run_all(...)`
- D. `requests.gather(...)`

**Q15. Agar `async def fetch(): return 42` ko bina `await` lagaye call karein (`res = fetch()`), toh `res` kya hoga?**
- A. `42`
- B. `None`
- C. Ek coroutine object (function body execute nahi hoga)
- D. `SyntaxError`

---

### My Answers
- Q1: B
- Q2: C
- Q3: C
- Q4: A
- Q5: D
- Q6: B
- Q7: B
- Q8: B
- Q9: A
- Q10: B
- Q11: B
- Q12: B
- Q13: A (currect --> B)
- Q14: A
- Q15: C

**Score:** `14 / 15`
