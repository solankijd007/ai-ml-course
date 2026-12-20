"""Day 14 — Week 2 Practical Coding Assessment (3 Integrative Challenges).

Combines Days 08–13: OOP, JSON/CSV, lambda/sorted/filter, requests, and asyncio.

Run in terminal:
    python exercises.py
"""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

# ==============================================================================
# Challenge 1: OOP + JSON Cost Report (`ExperimentTracker`)
# ==============================================================================
# Create a class `ExperimentTracker` with:
#   - `__init__(self)`: initializes `self.runs = []` (list of dicts)
#   - `add_run(self, model: str, accuracy: float, cost_usd: float)`
#   - `best_run(self) -> dict | None`: returns the run with highest `accuracy` using `max(..., key=lambda ...)`
#   - `save_json(self, filepath: Path)`: writes `self.runs` to JSON with `indent=2`
# Add 3 runs, print the best run, and save to `BASE_DIR / "week2_runs.json"`.
print("--- Challenge 1: OOP + JSON ExperimentTracker ---")
# TODO: Write your code below


# ==============================================================================
# Challenge 2: Live Currency API + CSV Portfolio Export (`requests` + `csv`)
# ==============================================================================
# 1. Fetch live USD rates from `https://open.er-api.com/v6/latest/USD` (with timeout=10 & raise_for_status)
# 2. Given `inr_budgets = [5000, 15000, 50000]`:
#    Convert each INR amount into USD (`inr / usd_to_inr_rate`) using `map()` + `lambda`
# 3. Save rows [{"inr": ..., "usd": round(..., 2)}] to `BASE_DIR / "budget_conversion.csv"` using `csv.DictWriter`
# 4. Read `budget_conversion.csv` back with `csv.DictReader` and print each row!
print("\n--- Challenge 2: Live Currency API + CSV Export ---")
inr_budgets = [5000, 15000, 50000]
# TODO: Write your code below


# ==============================================================================
# Challenge 3: Async Multi-Agent Task Runner (`asyncio` + `filter` + `sorted`)
# ==============================================================================
# Write `async def run_agent(name: str, delay: float, confidence: float) -> dict`:
#   - `await asyncio.sleep(delay)`
#   - returns `{"agent": name, "confidence": confidence, "delay": delay}`
# Inside `async def run_pipeline()`:
#   1. Run 4 agents concurrently with `asyncio.gather(...)`:
#        ("Retriever", 0.4, 0.91), ("SQLAgent", 0.6, 0.74), ("Coder", 0.3, 0.88), ("Reviewer", 0.5, 0.95)
#   2. Filter agents with `confidence >= 0.80`
#   3. Sort them by `confidence` descending
#   4. Print the ranked agents and total elapsed time (~0.60s!)
print("\n--- Challenge 3: Async Multi-Agent Pipeline ---")
# TODO: Write your code below
