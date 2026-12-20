"""Day 13 — Async/Await Basics with asyncio: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""
import asyncio

# 1. Basic coroutine (`async def` + `await` + `asyncio.run`)
# TODO: Write an async function `greet_async(name)` that waits 0.5s with asyncio.sleep
# and returns f"Hello {name}!". Run it using asyncio.run(...)
async def greet_async(name: str) -> str:
    await asyncio.sleep(0.5)
    return f"Hello {name}!"

async def main() -> None:
    greeting = await greet_async("Hello Jagdish")
    print(greeting)

asyncio.run(main())



# 2. Sequential vs Concurrent timing (`time.perf_counter()`)
# TODO: Write an async function `fetch_chunk(chunk_id)` sleeping 1s and returning f"chunk_{chunk_id}"
# Call it twice sequentially (await ...; await ...) and measure total time (~2s)
async def fetch_chunk(chunk_id: int) -> str:
    await asyncio.sleep(1)
    return f"chunk_{chunk_id}"

async def sequential_fetch() -> None:
    import time
    start_time = time.perf_counter()
    result1 = await fetch_chunk(1)
    result2 = await fetch_chunk(2)
    total_time = time.perf_counter() - start_time
    print(f"Sequential results: {result1}, {result2} in {total_time:.2f}s")

asyncio.run(sequential_fetch())


# 3. `asyncio.gather()` for Concurrent Execution
# TODO: Run 3 calls to `fetch_chunk` concurrently using `await asyncio.gather(...)`
# Measure total time (~1s instead of 3s!) and print the list of results
async def concurrent_fetch() -> None:
    import time
    start_time = time.perf_counter()
    results = await asyncio.gather(fetch_chunk(1), fetch_chunk(2), fetch_chunk(3))
    total_time = time.perf_counter() - start_time
    print(f"Concurrent results: {results} in {total_time:.2f}s")

asyncio.run(concurrent_fetch())


# 4. Async Error Handling (`try / except` inside `async def`)
# TODO: Write `safe_async_call(should_fail: bool)` that raises ValueError if should_fail is True,
# and catch it cleanly inside an async caller
async def safe_async_call(should_fail: bool) -> str:
    if should_fail:
        raise ValueError("Intentional failure!")
    await asyncio.sleep(0.5)
    return "Success!"

async def test_safe_async_call() -> None:
    try:
        result = await safe_async_call(should_fail=True)
        print(result)
    except ValueError as e:
        print(f"Caught an error: {e}")

asyncio.run(test_safe_async_call())


# 5. Async with `return_exceptions=True` in `asyncio.gather`
# TODO: Test `await asyncio.gather(..., return_exceptions=True)` when one task fails
async def test_gather_with_exceptions() -> None:
    results = await asyncio.gather(
        safe_async_call(should_fail=False),
        safe_async_call(should_fail=True),
        return_exceptions=True
    )
    print(f"Gather results with exceptions: {results}")


asyncio.run(test_gather_with_exceptions())
