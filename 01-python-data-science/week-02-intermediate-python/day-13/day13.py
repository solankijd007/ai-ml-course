"""AI/ML Course - Day 13 Mini Project 13: Concurrent Multi-LLM Simulator.

Simulates querying Vector DB, SQL DB, and User Profile concurrently
before sending a combined prompt to multiple LLM providers in parallel.
"""

import asyncio
import time


async def fetch_vector_context(query: str) -> list[str]:
    await asyncio.sleep(0.8)
    return [f"Policy doc match for '{query}'", "Leave carry-forward rules"]


async def fetch_user_profile(user_id: str) -> dict:
    await asyncio.sleep(0.5)
    return {"user_id": user_id, "role": "Engineer"}


async def call_llm(provider: str, prompt: str, latency: float) -> dict:
    await asyncio.sleep(latency)
    return {
        "provider": provider,
        "latency_s": latency,
        "reply": f"[{provider}] Processed prompt ({len(prompt)} chars).",
    }


async def main() -> None:
    start = time.perf_counter()
    print("===== Concurrent RAG + Multi-LLM Pipeline =====")

    # Step 1: Fetch context & profile concurrently (~0.8s instead of 1.3s)
    chunks, profile = await asyncio.gather(
        fetch_vector_context("leave policy"),
        fetch_user_profile("u_101"),
    )
    print(f"Context loaded for {profile['role']}: {len(chunks)} chunks")

    combined_prompt = f"User ({profile['role']}): {chunks}"

    # Step 2: Query 3 LLM providers concurrently (~1.2s instead of 2.9s)
    responses = await asyncio.gather(
        call_llm("OpenAI", combined_prompt, 0.9),
        call_llm("Gemini", combined_prompt, 0.7),
        call_llm("Claude", combined_prompt, 1.2),
    )

    for res in responses:
        print(f"- {res['provider']} ({res['latency_s']}s): {res['reply']}")

    total_time = time.perf_counter() - start
    print(f"\nTotal pipeline time: {total_time:.2f}s (instead of ~4.20s sequential!)")


if __name__ == "__main__":
    asyncio.run(main())
