# Day 13 — Basic `async` / `await` (`asyncio`)

- **Date:** 2026-12-19
- **Phase:** Month 1 — Week 2: Intermediate Python
- **Daily Target:** 4 Hours (`30%` Theory + `70%` Practical)

---

## 🎯 Today's Learning Objectives
1. Synchronous vs Asynchronous execution (kyun LLMs, FastAPI, aur MCP servers `async` use karte hain!)
2. `async def` (Coroutine) and `await`
3. `asyncio.run(main())` entrypoint
4. Concurrent execution with `asyncio.gather(...)` (JS `Promise.all` jaisa!)
5. `await asyncio.sleep(...)` vs blocking `time.sleep(...)`
6. **Mini Project 13:** Concurrent Multi-LLM Benchmark Simulator (`day13.py`)

---

## 📘 Complete Concept Guide (Hindi + English Terms)

### 1. Why `async` / `await` in AI Engineering?
Suppose aapke app ko 3 LLM APIs ya 3 database/vector queries call karni hain, aur har ek me `2 seconds` lagte hain:
- **Synchronous (one-by-one):** `2 + 2 + 2 = 6 seconds`
- **Asynchronous (concurrently):** `max(2, 2, 2) = ~2 seconds`!

| JavaScript / TypeScript | Python (`import asyncio`) | Kaam |
| :--- | :--- | :--- |
| `async function fetchAI()` | `async def fetch_ai():` | Async function (Coroutine) define karna |
| `await fetchAI()` | `await fetch_ai()` | Async call ka result aane tak pause karna |
| `await Promise.all([a(), b()])` | `await asyncio.gather(a(), b())` | Multiple tasks **parallel/concurrently** chalana |
| *(Event loop automatic in JS)* | `asyncio.run(main())` | Python me event loop start karke run karna |

---

### 2. Basic Example (`async def`, `await`, `asyncio.run`)

```python
import asyncio

async def ask_llm(prompt: str) -> str:
    print(f"Sending: {prompt}")
    await asyncio.sleep(1)   # Non-blocking wait (API latency simulation)
    return f"Answer for '{prompt}'"

async def main() -> None:
    reply = await ask_llm("What is RAG?")
    print(reply)

asyncio.run(main())
```

> **Golden Rule:** `async def` ke andar kabhi `time.sleep()` use mat karein — wo poora event loop freeze (block) kar deta hai. Hamesha **`await asyncio.sleep()`** use karein!

---

### 3. Concurrent Tasks with `asyncio.gather()`

```python
import asyncio
import time

async def call_provider(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name} done in {delay}s"

async def main() -> None:
    start = time.perf_counter()

    # Teeno tasks ek saath start honge!
    results = await asyncio.gather(
        call_provider("OpenAI", 1.5),
        call_provider("Gemini", 1.0),
        call_provider("Claude", 1.2),
    )

    elapsed = time.perf_counter() - start
    print("Results:", results)
    print(f"Total time: {elapsed:.2f}s (instead of 3.70s!)")

asyncio.run(main())
```

---

## 📁 Files in This Folder
1. [`practice.py`](./practice.py) — Coroutines, `await`, `asyncio.sleep`, aur `asyncio.gather` practice
2. [`day13.py`](./day13.py) — Mini Project 13: Concurrent Multi-LLM & RAG Retriever Simulator
3. [`exercises.py`](./exercises.py) — 5 Async Python Exercises
4. [`quiz.md`](./quiz.md) — Day 13 Progress Test (8 Questions)
5. [`notes.md`](./notes.md) — Aaj ke revision notes likhein
