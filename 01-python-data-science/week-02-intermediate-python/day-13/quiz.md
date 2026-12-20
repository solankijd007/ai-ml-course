# Day 13 — Progress Test (8 Questions | 1 Mark Each)

Attempt all questions yourself first before checking answers.

---

### Questions

**Q1. Python me asynchronous function (coroutine) define karne ke liye kaunsa keyword use hota hai?**
- A. `def async`
- B. `async def`
- C. `coroutine`
- D. `await def`

**Q2. Top-level par ek async `main()` function ko run karne ka sahi tarika kaunsa hai?**
- A. `main()`
- B. `await main()` (outside any function)
- C. `asyncio.run(main())`
- D. `run_async(main)`

**Q3. Multiple async tasks ko concurrently (ek saath) chalane aur unke results lene ke liye kya use karte hain?**
- A. `asyncio.gather(...)`
- B. `asyncio.sync(...)`
- C. `asyncio.loop(...)`
- D. `asyncio.join(...)`

**Q4. `async def` function ke andar non-blocking wait karne ke liye kya likhna chahiye?**
- A. `time.sleep(1)`
- B. `await asyncio.sleep(1)`
- C. `asyncio.wait(1)`
- D. `sleep(1)`

**Q5. Agar aap `async def` ke andar galti se `time.sleep(5)` likh dein toh kya hoga?**
- A. Wo non-blocking wait karega
- B. Wo poora event loop 5 seconds ke liye block (freeze) kar dega
- C. SyntaxError aayega
- D. Kuch nahi hoga

**Q6. Agar ek async function `async def get_data(): return 10` ko aap bina `await` lagaye call karein (`x = get_data()`), toh `x` kya hoga?**
- A. `10`
- B. `None`
- C. Ek coroutine object (aur function ka body execute nahi hoga)
- D. `10.0`

**Q7. JavaScript ke `await Promise.all([t1(), t2()])` ke equivalent Python me kya hai?**
- A. `await asyncio.gather(t1(), t2())`
- B. `await asyncio.all([t1(), t2()])`
- C. `await t1() + t2()`
- D. `asyncio.promise(t1(), t2())`

**Q8. Kisi async call par maximum time limit lagane ke liye (jaise 2 seconds baad cancel karna) kaunsa function use hota hai?**
- A. `asyncio.timeout_stop()`
- B. `asyncio.wait_for(coro, timeout=2.0)`
- C. `asyncio.sleep(2.0)`
- D. `asyncio.break(2.0)`

---

### My Answers
- Q1: B
- Q2: C
- Q3: A
- Q4: B
- Q5: B
- Q6: C
- Q7: A
- Q8: B

**Score:** `8 / 8`
