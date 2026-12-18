"""Day 10 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""
import json
import csv
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent
# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Parse Mock LLM JSON Response
# Given raw_response = '{"answer": "RAG combines retrieval with generation.", "tokens": 42, "grounded": true}'
# 1. Parse it into a Python dictionary using json.loads()
# 2. Print the answer and token count
# 3. Check type(data["grounded"])
print("--- Exercise 1: Parse LLM JSON ---")
raw_response = '{"answer": "RAG combines retrieval with generation.", "tokens": 42, "grounded": true}'
# TODO: Write your code below
data = json.loads(raw_response)
print("Answer:", data["answer"])
print("Token Count:", data["tokens"])
print("Grounded Type:", type(data["grounded"]))


# Exercise 2: Save & Load User Settings (`settings.json`)
# Create a dict `settings = {"theme": "dark", "model": "gemini-2.5-flash", "max_tokens": 1024}`
# 1. Save it to `settings.json` inside `day-10/` using Path(__file__).parent
# 2. Load it back from `settings.json`, update `max_tokens` to 2048, and save again
print("\n--- Exercise 2: Save & Load settings.json ---")
# TODO: Write your code below
settings = {"theme": "dark", "model": "gemini-2.5-flash", "max_tokens": 1024}
settings_file = BASE_DIR / "settings.json"

with open(settings_file, "w") as f:
    json.dump(settings, f, indent=2)

with open(settings_file, "r") as f:
    loaded_settings = json.load(f)
    loaded_settings["max_tokens"] = 2048

with open(settings_file, "w") as f:
    json.dump(loaded_settings, f, indent=2)


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Write & Read Student CSV (`students.csv`)
# 1. Write 4 student records (name, maths, science) to `students.csv` using csv.DictWriter
# 2. Read `students.csv` with csv.DictReader and print each student's average score
#    (Remember: CSV values come back as strings -> convert to float/int!)
print("\n--- Exercise 3: Student CSV Average ---")
# TODO: Write your code below
students_file = BASE_DIR / "students.csv"
# Writing student records to CSV
students_data = [
    {"name": "Alice", "maths": 85, "science": 90},
    {"name": "Bob", "maths": 78, "science": 82},
    {"name": "Charlie", "maths": 92, "science": 88},
    {"name": "Diana", "maths": 80, "science": 85}
]
with open(students_file, "w", newline="") as f:
    fieldnames = ["name", "maths", "science"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    for student in students_data:
        writer.writerow(student)

# Reading student records and calculating average
with open(students_file, "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        maths_score = float(row["maths"])
        science_score = float(row["science"])
        average_score = (maths_score + science_score) / 2
        print(f"{row['name']}'s Average Score: {average_score:.2f}")
    


# Exercise 4: Safe JSON Extractor Function
# Write a function `safe_parse_json(text: str) -> dict | None` that:
#   - Tries `json.loads(text)`
#   - Catches `json.JSONDecodeError` and returns `None`
# Test with valid JSON '{"status": "ok"}' AND invalid JSON '{"status": ok}'
print("\n--- Exercise 4: Safe JSON Parser ---")
# TODO: Write your code below
json_valid = '{"status": "ok"}'
json_invalid = '{"status": ok}'

def safe_parse_json(text: str) -> dict | None:
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        return None

print(f"Valid JSON: {safe_parse_json(json_valid)}")
print(f"Invalid JSON: {safe_parse_json(json_invalid)}")


# Exercise 5: Convert CSV Records to JSON File
# Read the `students.csv` you created in Exercise 3, convert each row's marks to integers,
# and save the resulting list of dictionaries to `students.json` with indent=2.
print("\n--- Exercise 5: CSV to JSON Converter ---")
# TODO: Write your code below
students_json_file = BASE_DIR / "students.json"

with open(students_file, "r") as f:
    reader = csv.DictReader(f)
    students_list = []
    for row in reader:
        student = {
            "name": row["name"],
            "maths": int(row["maths"]),
            "science": int(row["science"])
        }
        students_list.append(student)

with open(students_json_file, "w") as f:
    json.dump(students_list, f, indent=2)
