"""Day 14 — Week 2 Practical Coding Assessment (3 Integrative Challenges).

Combines Days 08–13: OOP, JSON/CSV, lambda/sorted/filter, requests, and asyncio.

Run in terminal:
    python exercises.py
"""

from pathlib import Path
import json
import requests
import asyncio
import csv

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
class ExperimentTracker:
    def __init__(self):
        self.runs = []

    def add_run(self, model: str, accuracy: float, cost_usd: float):
        self.runs.append({"model": model, "accuracy": accuracy, "cost_usd": cost_usd})

    def best_run(self):
        return max(self.runs, key=lambda run: run["accuracy"]) if self.runs else None

    def save_json(self, filepath: Path):
        with open(filepath, "w") as f:
            json.dump(self.runs, f, indent=2)

week2_tracker = ExperimentTracker()
week2_tracker.add_run("Model A", 0.85, 100.0)
week2_tracker.add_run("Model B", 0.92, 150.0)
week2_tracker.add_run("Model C", 0.78, 80.0)

print("Best Run:", week2_tracker.best_run())
week2_tracker.save_json(BASE_DIR / "week2_runs.json")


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
url = "https://open.er-api.com/v6/latest/USD"
response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()
usd_to_inr_rate = data["rates"]["INR"]

# Convert INR budgets to USD
usd_budgets = list(map(lambda inr: inr / usd_to_inr_rate, inr_budgets))

# Save to CSV
with open(BASE_DIR / "budget_conversion.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["inr", "usd"])
    writer.writeheader()
    for inr, usd in zip(inr_budgets, usd_budgets):
        writer.writerow({"inr": inr, "usd": round(usd, 2)})

# Read and print CSV
with open(BASE_DIR / "budget_conversion.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)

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
async def run_agent(name: str, delay: float, confidence: float) -> dict:
    await asyncio.sleep(delay)
    return {"agent": name, "confidence": confidence, "delay": delay}

async def run_pipeline():
    start_time = asyncio.get_event_loop().time()
    
    tasks = [
        run_agent("Retriever", 0.4, 0.91),
        run_agent("SQLAgent", 0.6, 0.74),
        run_agent("Coder", 0.3, 0.88),
        run_agent("Reviewer", 0.5, 0.95)
    ]
    
    results = await asyncio.gather(*tasks)
    
    filtered_results = list(filter(lambda x: x["confidence"] >= 0.80, results))
    sorted_results = sorted(filtered_results, key=lambda x: x["confidence"], reverse=True)
    
    for agent in sorted_results:
        print(agent)
    
    end_time = asyncio.get_event_loop().time()
    print(f"Total elapsed time: {end_time - start_time:.2f}s")

asyncio.run(run_pipeline())
