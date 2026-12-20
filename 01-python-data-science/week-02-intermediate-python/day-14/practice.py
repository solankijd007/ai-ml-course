"""Day 14 — Week 2 Quick Warm-up (Revision of Key Concepts).

Run:
    python practice.py
"""

import asyncio
import json

# Warm-up 1: OOP + Inheritance
class BaseTool:
    def __init__(self, name: str) -> None:
        self.name = name

    def run(self, query: str) -> str:
        return f"[{self.name}] -> {query}"


class SearchTool(BaseTool):
    def run(self, query: str) -> str:
        return f"[WebSearch: {self.name}] Searching '{query}'..."


tool = SearchTool("DuckDuckGo")
print(tool.run("LangGraph docs"))


# Warm-up 2: filter() + sorted(key=lambda) + json.dumps()
chunks = [
    {"id": 1, "score": 0.65, "text": "irrelevant"},
    {"id": 2, "score": 0.92, "text": "important rule"},
    {"id": 3, "score": 0.84, "text": "policy detail"},
]
top = sorted(filter(lambda c: c["score"] >= 0.80, chunks), key=lambda c: c["score"], reverse=True)
print(json.dumps(top, indent=2))


# Warm-up 3: asyncio.gather()
async def ping(service: str, delay: float) -> str:
    await asyncio.sleep(delay)
    return f"{service}: UP"


async def main() -> None:
    statuses = await asyncio.gather(ping("FastAPI", 0.2), ping("Postgres", 0.3))
    print("Services:", statuses)


asyncio.run(main())
