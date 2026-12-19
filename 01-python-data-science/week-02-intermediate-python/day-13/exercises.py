"""Day 13 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Async Countdown Timer
# Write an `async def countdown(n: int)` that prints n down to 1 with `await asyncio.sleep(0.3)`
# between numbers, then prints "Go!". Run with `asyncio.run(...)`.
print("--- Exercise 1: Async Countdown ---")
# TODO: Write your code below


# Exercise 2: Parallel Model Health Check (`asyncio.gather`)
# Write `async def check_service(name: str, delay: float) -> str`
# that sleeps `delay` seconds and returns `f"{name}: OK"`.
# Run checks for ("Auth API", 0.4), ("Vector DB", 0.6), ("LLM Gateway", 0.5)
# concurrently using `asyncio.gather()` and print all results + total elapsed time.
print("\n--- Exercise 2: Parallel Health Check ---")
# TODO: Write your code below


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


# Exercise 4: Async Timeout Protection (`asyncio.wait_for`)
# Write `async def slow_api() -> str` that sleeps 3 seconds and returns "Done".
# Call it inside `try/except asyncio.TimeoutError` using `await asyncio.wait_for(slow_api(), timeout=1.0)`.
# Print "Request timed out!" if it exceeds 1 second.
print("\n--- Exercise 4: Async Timeout ---")
# TODO: Write your code below


# Exercise 5: Sequential vs Concurrent Speedup Calculator
# Write a helper `async def task(delay: float)` sleeping `delay` seconds.
# Measure:
#   1. Sequential time for 3 tasks of 0.4s each
#   2. Concurrent time (`asyncio.gather`) for 3 tasks of 0.4s each
# Print the speedup factor (seq_time / conc_time)!
print("\n--- Exercise 5: Speedup Calculator ---")
# TODO: Write your code below
