"""Day 13 — Async/Await Basics with asyncio: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Basic coroutine (`async def` + `await` + `asyncio.run`)
# TODO: Write an async function `greet_async(name)` that waits 0.5s with asyncio.sleep
# and returns f"Hello {name}!". Run it using asyncio.run(...)


# 2. Sequential vs Concurrent timing (`time.perf_counter()`)
# TODO: Write an async function `fetch_chunk(chunk_id)` sleeping 1s and returning f"chunk_{chunk_id}"
# Call it twice sequentially (await ...; await ...) and measure total time (~2s)


# 3. `asyncio.gather()` for Concurrent Execution
# TODO: Run 3 calls to `fetch_chunk` concurrently using `await asyncio.gather(...)`
# Measure total time (~1s instead of 3s!) and print the list of results


# 4. Async Error Handling (`try / except` inside `async def`)
# TODO: Write `safe_async_call(should_fail: bool)` that raises ValueError if should_fail is True,
# and catch it cleanly inside an async caller


# 5. Async with `return_exceptions=True` in `asyncio.gather`
# TODO: Test `await asyncio.gather(..., return_exceptions=True)` when one task fails
