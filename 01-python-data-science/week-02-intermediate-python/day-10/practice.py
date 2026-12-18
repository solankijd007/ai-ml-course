"""Day 10 — JSON and CSV Handling: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. json.dumps() & json.loads() (Strings <-> Dict)
# TODO: Create a Python dict `llm_config`, convert to formatted JSON string using json.dumps(..., indent=2)
# Then parse it back with json.loads() and print one value


# 2. Safe JSON Parsing with try/except json.JSONDecodeError
# TODO: Try parsing broken_json = '{"model": "gpt-4o-mini", "temp": }' and handle JSONDecodeError


# 3. json.dump() & json.load() (File Write & Read)
# TODO: Save a list of dicts to "models.json" using json.dump(..., indent=2), then read it back with json.load()


# 4. Writing a CSV file with csv.DictWriter (newline="")
# TODO: Write 3 rows with columns ["model", "accuracy"] into "results.csv"


# 5. Reading a CSV file with csv.DictReader
# TODO: Read "results.csv", convert accuracy to float, and print each row
