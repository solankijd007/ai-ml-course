# Day 12 — API Requests using `requests`

- **Date:** 2026-12-18
- **Phase:** Month 1 — Week 2: Intermediate Python
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. HTTP Basics: `GET` vs `POST`, Status Codes (`200`, `201`, `400`, `401`, `404`, `429`, `500`)
2. `requests.get(url, params=..., headers=..., timeout=10)`
3. `requests.post(url, json=..., headers=..., timeout=10)` (yahi pattern OpenAI/Gemini REST APIs me use hota hai!)
4. Safe Error Handling: `response.raise_for_status()` + `try/except requests.exceptions.RequestException`
5. **Mini Project 12 (Week 2 Project):** Live Weather & Currency CLI App (`day12.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. `requests.get()` — Data Fetch Karna (JS `fetch()` jaisa!)
JavaScript me `await fetch(url)` karte hain; Python me synchronous API calls ke liye **`requests.get()`** sabse popular library hai.

```python
import requests

url = "https://open.er-api.com/v6/latest/USD"

try:
    response = requests.get(url, timeout=10)   # hamesha timeout lagayein!
    response.raise_for_status()                # 4xx/5xx error ho toh exception raise karega
    data = response.json()                     # JSON response -> Python dict
    print("1 USD =", data["rates"]["INR"], "INR")
except requests.exceptions.RequestException as err:
    print("API Request Failed:", err)
```

---

### 2. Query Parameters (`params={...}`) & Headers (`headers={...}`)
URL me `?name=Ahmedabad&count=1` khud jodne ke bajay `params={}` dictionary pass karein — `requests` URL encoding khud kar leta hai:

```python
geo_url = "https://geocoding-api.open-meteo.com/v1/search"
res = requests.get(geo_url, params={"name": "Ahmedabad", "count": 1}, timeout=10)
res.raise_for_status()
city = res.json()["results"][0]
print(city["name"], city["latitude"], city["longitude"])
```

**Authentication Headers (OpenAI/Gemini/GitHub APIs me use hota hai):**
```python
headers = {
    "Authorization": "Bearer YOUR_API_KEY",
    "Content-Type": "application/json",
}
```

---

### 3. `requests.post()` — Server ko Data Bhejna
LLM APIs ko prompt bhejne ke liye `POST` request aur `json={...}` body use hoti hai:

```python
post_url = "https://jsonplaceholder.typicode.com/posts"
payload = {"title": "AI Engineer", "body": "Learning Python requests", "userId": 1}

res = requests.post(post_url, json=payload, timeout=10)
print("Status:", res.status_code)   # 201 Created
print("Created:", res.json())
```

---

### 4. Important HTTP Status Codes (Must Know!)
| Code | Meaning | Real Meaning |
| :--- | :--- | :--- |
| `200` | OK | Request successful |
| `201` | Created | New resource created (`POST`) |
| `400` | Bad Request | Galat input / payload |
| `401` | Unauthorized | API key missing ya invalid |
| `404` | Not Found | Endpoint ya resource galat hai |
| `429` | Too Many Requests | Rate limit cross ho gayi (AI APIs me common!) |
| `500` | Internal Server Error | Server side bug/crash |

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — GET, query `params`, POST, status codes, aur error handling practice
2. [`day12.py`](./day12.py) — **Week 2 Capstone Practice:** Live Weather + Currency CLI App (Open-Meteo + Open ER API)
3. [`exercises.py`](./exercises.py) — 5 API Practice Exercises
4. [`quiz.md`](./quiz.md) — Day 12 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
