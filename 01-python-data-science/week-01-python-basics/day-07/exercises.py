"""Day 07 — Week 1 Practical Coding Assessment (3 Integrative Challenges).

Combines Days 01–06: functions, lists, dicts, sets, loops, conditions,
list comprehension, try/except, and file I/O.

Run in terminal:
    python exercises.py
"""

from pathlib import Path

# ==============================================================================
# Challenge 1: AI Job Readiness Checker (Sets + Functions + Conditions)
# ==============================================================================
# Write a function `evaluate_candidate(required_skills, my_skills)` that:
#   1. Uses sets to find matched skills and missing skills
#   2. Calculates match percentage = (len(matched) / len(required_skills)) * 100
#   3. Returns a dictionary: {"matched": ..., "missing": ..., "match_pct": ...}
# Test it with:
#   required = {"Python", "SQL", "FastAPI", "Docker", "RAG", "PyTorch"}
#   mine = {"Python", "SQL", "TypeScript", "React", "Docker"}
print("--- Challenge 1: AI Job Readiness Checker ---")
# TODO: Write your code below
def evaluate_candidate(required_skills: set[str], my_skills: set[str]) -> dict[str, any]: # type: ignore
    matched = required_skills.intersection(my_skills)
    missing = required_skills.difference(my_skills)
    match_pct = (len(matched) / len(required_skills)) * 100 if required_skills else 0
    return {
        "matched": matched,
        "missing": missing,
        "match_pct": match_pct
    }

required = {"Python", "SQL", "FastAPI", "Docker", "RAG", "PyTorch"}
mine = {"Python", "SQL", "TypeScript", "React", "Docker"}
result = evaluate_candidate(required, mine)
print("Matched Skills:", result["matched"])
print("Missing Skills:", result["missing"])
print(f"Match Percentage: {result['match_pct']:.2f}%")  # display with 2 decimal places


# ==============================================================================
# Challenge 2: Clean & Summarize Raw Student Scores (Strings + List Comp + Dicts)
# ==============================================================================
# Given raw_records = ["  Jagdish : 88 ", " rahul:invalid ", " Priya:94", "Aman : 35 ", "neha : 76 "]
# Write a function `parse_records(records)` that:
#   1. Loops through each string, splits by ":" and strips whitespace
#   2. Safely converts score to int using try/except ValueError (skip invalid rows!)
#   3. Stores valid records in a dict {name_titlecase: score}
#   4. Uses list comprehension to list names of students who passed (score >= 40)
# Print the valid dictionary, passed list, and class average.
print("\n--- Challenge 2: Clean & Summarize Raw Scores ---")
raw_records = ["  Jagdish : 88 ", " rahul:invalid ", " Priya:94", "Aman : 35 ", "neha : 76 "]
# TODO: Write your code below
def parse_records(records: list[str]) -> tuple[dict[str, int], list[str], float]:
    valid_records = {}
    for record in records:
        try:
            name, score_str = record.split(":")
            name = name.strip().title()
            score = int(score_str.strip())
            valid_records[name] = score
        except ValueError:
            continue # Skip invalid rows

    passed_students = [name for name, score in valid_records.items() if score >= 40]
    average_score = sum(valid_records.values()) / len(valid_records) if valid_records else 0
    return valid_records, passed_students, average_score

valid_dict, passed_list, class_avg = parse_records(raw_records)
print("Valid Records:", valid_dict)
print("Passed Students:", passed_list)
print(f"Class Average: {class_avg:.2f}")  # display with 2 decimal places

# ==============================================================================
# Challenge 3: Persistent AI Prompt Log Analyzer (File I/O + Dicts + Functions)
# ==============================================================================
# 1. Write sample lines to "prompt_logs.txt" (using Path(__file__).parent / "prompt_logs.txt"):
#       gpt-4o-mini,1200
#       gemini-flash,800
#       gpt-4o-mini,1500
#       claude-sonnet,2000
#       gemini-flash,invalid
# 2. Write a function `summarize_prompt_logs(filepath: Path) -> dict[str, int]` that:
#       - Reads the file safely (try/except FileNotFoundError)
#       - Splits each line by ",", safely parses tokens with try/except ValueError
#       - Aggregates total tokens per model in a dictionary
# 3. Call the function and print each model's total tokens cleanly.
print("\n--- Challenge 3: Prompt Log Analyzer ---")
# TODO: Write your code below
def summarize_prompt_logs(filepath: Path) -> dict[str, int]:
    token_summary = {}
    try:
        with open(filepath, "r") as file:
            for line in file:
                try:
                    model, tokens_str = line.strip().split(",")
                    tokens = int(tokens_str)
                    token_summary[model] = token_summary.get(model, 0) + tokens
                except ValueError:
                    continue  # Skip invalid rows
    except FileNotFoundError:
        print(f"File not found: {filepath}")
    return token_summary

# Write sample lines to "prompt_logs.txt"
log_file_path = Path(__file__).parent / "prompt_logs.txt"
sample_logs = [
    "gpt-4o-mini,1200",
    "gemini-flash,800",
    "gpt-4o-mini,1500",
    "claude-sonnet,2000",
    "gemini-flash,invalid"
]
with open(log_file_path, "w") as log_file:
    log_file.write("\n".join(sample_logs))

# Call the function and print results
token_totals = summarize_prompt_logs(log_file_path)
print("Total Tokens per Model:")
for model, total_tokens in token_totals.items():
    print(f"{model}: {total_tokens}")


