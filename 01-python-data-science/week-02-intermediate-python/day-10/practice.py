"""Day 10 — JSON and CSV Handling: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""
import json
import csv
from pathlib import Path
# 1. json.dumps() & json.loads() (Strings <-> Dict)
# TODO: Create a Python dict `llm_config`, convert to formatted JSON string using json.dumps(..., indent=2)
# Then parse it back with json.loads() and print one value

llm_config = {
    "model": "gpt-4o-mini",
    "temperature": 0.7
}
json_string = json.dumps(llm_config, indent=2)
print("Formatted JSON String:")
print(json_string)

parsed_config = json.loads(json_string)
print("Parsed Value (Model):", parsed_config["model"])


# 2. Safe JSON Parsing with try/except json.JSONDecodeError
# TODO: Try parsing broken_json = '{"model": "gpt-4o-mini", "temp": }' and handle JSONDecodeError
broken_json = '{"model": "gpt-4o-mini", "temp": }'
try:
    json.loads(broken_json)
except json.JSONDecodeError as e:
    print("JSONDecodeError:", e)


# 3. json.dump() & json.load() (File Write & Read)
# TODO: Save a list of dicts to "models.json" using json.dump(..., indent=2), then read it back with json.load()
json_data = [
    {"model": "gpt-4o-mini", "accuracy": 0.95},
    {"model": "gpt-3.5-turbo", "accuracy": 0.90}
]
models_file = Path(__file__).resolve().parent / "models.json"

with open(models_file, "w") as f:
    json.dump(json_data, f, indent=2)

with open(models_file, "r") as f:
    loaded_data = json.load(f)
print("Loaded Data from models.json:")
for item in loaded_data:
    print(item)



# 4. Writing a CSV file with csv.DictWriter (newline="")
# TODO: Write 3 rows with columns ["model", "accuracy"] into "results.csv"
results_file = Path(__file__).resolve().parent / "results.csv"
with open(results_file, "w", newline="") as f:
    fieldnames = ["model", "accuracy"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerow({"model": "gpt-4o-mini", "accuracy": 0.95})
    writer.writerow({"model": "gpt-3.5-turbo", "accuracy": 0.90})
    writer.writerow({"model": "gpt-neo", "accuracy": 0.85})


# 5. Reading a CSV file with csv.DictReader
# TODO: Read "results.csv", convert accuracy to float, and print each row
with open(results_file, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["accuracy"] = float(row["accuracy"])
        print(row)
