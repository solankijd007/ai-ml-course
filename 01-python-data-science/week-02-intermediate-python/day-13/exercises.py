"""Day 13 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""
import asyncio

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Async Countdown Timer
# Write an `async def countdown(n: int)` that prints n down to 1 with `await asyncio.sleep(0.3)`
# between numbers, then prints "Go!". Run with `asyncio.run(...)`.
print("--- Exercise 1: Async Countdown ---")
# TODO: Write your code below
async def countdown(n: int) -> None:
    for i in range(n, 0, -1):
        print(i)
        await asyncio.sleep(0.3)
    print("Go!")

asyncio.run(countdown(5))

# Exercise 2: Parallel Model Health Check (`asyncio.gather`)
# Write `async def check_service(name: str, delay: float) -> str`
# that sleeps `delay` seconds and returns `f"{name}: OK"`.
# Run checks for ("Auth API", 0.4), ("Vector DB", 0.6), ("LLM Gateway", 0.5)
# concurrently using `asyncio.gather()` and print all results + total elapsed time.
print("\n--- Exercise 2: Parallel Health Check ---")
# TODO: Write your code below
async def check_service(name: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{name}: OK"

async def main() -> None:
    import time
    start_time = time.perf_counter()
    results = await asyncio.gather(
        check_service("Auth API", 0.4),
        check_service("Vector DB", 0.6),
        check_service("LLM Gateway", 0.5)
    )
    total_time = time.perf_counter() - start_time
    print(f"Health Check Results: {results} in {total_time:.2f}s")

asyncio.run(main())


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Async Batch Embedding Simulator
# Write `async def embed_text(doc_id: int, text: str) -> dict`:
#   - Sleeps 0.3s
#   - Returns {"id": doc_id, "length": len(text)}
# Process docs = ["What is AI?", "Explain RAG", "Python asyncio"] concurrently
# using list comprehension + `asyncio.gather(*tasks)`.
print("\n--- Exercise 3: Batch Embedding Simulator ---")
docs = ["What is AI?", "Explain RAG", "Python asyncio"]
# TODO: Write your code below
async def embed_text(doc_id: int, text: str) -> dict:
    await asyncio.sleep(0.3)
    return {"id": doc_id, "length": len(text)}

tasks = [embed_text(i, doc) for i, doc in enumerate(docs)]
async def main_1() -> None:
    results = await asyncio.gather(*tasks)
    print(f"Embedding Results: {results}")

asyncio.run(main_1())


# Exercise 4: Async Timeout Protection (`asyncio.wait_for`)
# Write `async def slow_api() -> str` that sleeps 3 seconds and returns "Done".
# Call it inside `try/except asyncio.TimeoutError` using `await asyncio.wait_for(slow_api(), timeout=1.0)`.
# Print "Request timed out!" if it exceeds 1 second.
print("\n--- Exercise 4: Async Timeout ---")
# TODO: Write your code below
async def slow_api() -> str:
    await asyncio.sleep(3)
    return "Done"

async def main_2() -> None:
    try:
        result = await asyncio.wait_for(slow_api(), timeout=1.0)
        print(result)
    except asyncio.TimeoutError:
        print("Request timed out!")

asyncio.run(main_2())


# Exercise 5: Sequential vs Concurrent Speedup Calculator
# Write a helper `async def task(delay: float)` sleeping `delay` seconds.
# Measure:
#   1. Sequential time for 3 tasks of 0.4s each
#   2. Concurrent time (`asyncio.gather`) for 3 tasks of 0.4s each
# Print the speedup factor (seq_time / conc_time)!
print("\n--- Exercise 5: Speedup Calculator ---")
# TODO: Write your code below
async def task(delay: float) -> None:
    await asyncio.sleep(delay)

async def sequential_tasks() -> float:
    import time
    start_time = time.perf_counter()
    await task(0.4)
    await task(0.4)
    await task(0.4)
    return time.perf_counter() - start_time

async def concurrent_tasks() -> float:
    import time
    start_time = time.perf_counter()
    await asyncio.gather(task(0.4), task(0.4), task(0.4))
    return time.perf_counter() - start_time

async def main_3() -> None:
    seq_time = await sequential_tasks()
    conc_time = await concurrent_tasks()
    speedup = seq_time / conc_time if conc_time > 0 else 0
    print(f"Sequential Time: {seq_time:.2f}s")
    print(f"Concurrent Time: {conc_time:.2f}s")
    print(f"Speedup: {speedup:.2f}x")

asyncio.run(main_3())
