"""Day 10 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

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


# Exercise 2: Save & Load User Settings (`settings.json`)
# Create a dict `settings = {"theme": "dark", "model": "gemini-2.5-flash", "max_tokens": 1024}`
# 1. Save it to `settings.json` inside `day-10/` using Path(__file__).parent
# 2. Load it back from `settings.json`, update `max_tokens` to 2048, and save again
print("\n--- Exercise 2: Save & Load settings.json ---")
# TODO: Write your code below


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Write & Read Student CSV (`students.csv`)
# 1. Write 4 student records (name, maths, science) to `students.csv` using csv.DictWriter
# 2. Read `students.csv` with csv.DictReader and print each student's average score
#    (Remember: CSV values come back as strings -> convert to float/int!)
print("\n--- Exercise 3: Student CSV Average ---")
# TODO: Write your code below


# Exercise 4: Safe JSON Extractor Function
# Write a function `safe_parse_json(text: str) -> dict | None` that:
#   - Tries `json.loads(text)`
#   - Catches `json.JSONDecodeError` and returns `None`
# Test with valid JSON '{"status": "ok"}' AND invalid JSON '{"status": ok}'
print("\n--- Exercise 4: Safe JSON Parser ---")
# TODO: Write your code below


# Exercise 5: Convert CSV Records to JSON File
# Read the `students.csv` you created in Exercise 3, convert each row's marks to integers,
# and save the resulting list of dictionaries to `students.json` with indent=2.
print("\n--- Exercise 5: CSV to JSON Converter ---")
# TODO: Write your code below
