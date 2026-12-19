# Day 12 — Progress Test (8 Questions | 1 Mark Each)

Attempt all questions yourself first before checking answers.

---

### Questions

**Q1. `requests.get(url)` se milne wale JSON response ko Python dictionary me convert karne ka sahi method kaunsa hai?**
- A. `response.text()`
- B. `response.json()`
- C. `response.dict()`
- D. `json.dump(response)`

**Q2. API request me `timeout=10` pass karna kyun zaroori hota hai?**
- A. Taaki response fast cache ho jaye
- B. Taaki agar server respond na kare toh program hamesha ke liye hang na ho
- C. Taaki API key automatic refresh ho
- D. Taaki JSON format ho jaye

**Q3. HTTP status code `200` aur `201` kya batate hain?**
- A. Server crash ho gaya
- B. Request fail ho gayi
- C. Request successful rahi (`200` OK, `201` Created)
- D. Rate limit exceed ho gayi

**Q4. OpenAI/Gemini API call me agar galat ya missing API key bheji jaye, toh aksar kaunsa status code aata hai?**
- A. `200`
- B. `401`
- C. `404`
- D. `500`

**Q5. LLM API me rate limit cross hone par kaunsa HTTP status code milta hai?**
- A. `400`
- B. `403`
- C. `429`
- D. `502`

**Q6. `response.raise_for_status()` kya karta hai?**
- A. Status code print karta hai
- B. Agar status code 4xx ya 5xx ho toh HTTPError raise karta hai
- C. Request ko dubara retry karta hai
- D. JSON ko string banata hai

**Q7. URL me `?name=Surat&count=1` jodne ke bajay `requests.get()` me kaunsa argument pass karna best practice hai?**
- A. `query={...}`
- B. `params={...}`
- C. `body={...}`
- D. `args={...}`

**Q8. `requests.post(url, json=payload)` me `json=payload` pass karne se kya hota hai?**
- A. Python dict ko JSON body me convert karke bhejta hai aur `Content-Type: application/json` set karta hai
- B. Sirf local file me save karta hai
- C. GET request bhejta hai
- D. Error aata hai

---

### My Answers
- Q1: B
- Q2: B
- Q3: C
- Q4: B
- Q5: C
- Q6: A (currect --> B)
- Q7: B
- Q8: A

**Score:** `7 / 8`
