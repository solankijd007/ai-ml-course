"""Day 04 — Sets and Dictionaries: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Sets: Unique items & removing duplicates from a list
# TODO: Create raw_ids = [101, 102, 101, 103, 102, 104], convert to set, print unique count
raw_ids = [101, 102, 101, 103, 102, 104]
unique_ids = set(raw_ids)
print(f"Unique IDs: {unique_ids}")
print(f"Count of Unique IDs: {len(unique_ids)}")


# 2. Set Operations (intersection &, difference -, union |)
# TODO: Compare required_skills and your_skills to print matching and missing skills
required_skills = {"Python", "SQL", "Git"}
your_skills = {"Python", "Docker", "FastAPI"}

matching_skills = required_skills & your_skills
missing_skills = required_skills - your_skills

print(f"Matching Skills: {matching_skills}")
print(f"Missing Skills: {missing_skills}")

# 3. Dictionaries: Create, Access with [] and .get(), Update, Pop
# TODO: Create a student or LLM config dict, read an existing key and a missing key safely with .get()
config = {"name": "Alice", "age": 25, "city": "New York"}
print(f"Name: {config['name']}")
print(f"Country: {config.get('country', 'Not Specified')}")

# 4. Looping through Dictionary (.keys(), .values(), .items())
# TODO: Create expenses = {"food": 450, "internet": 799, "books": 350} and print each item + total
expenses = {"food": 450, "internet": 799, "books": 350}
total = 0
for category, amount in expenses.items():
    print(f"{category.capitalize()}: ${amount}")
    total += amount
print(f"Total Expenses: ${total}")

# 5. Nested Dictionary (API Response Simulation)
# TODO: Create a dict representing an LLM response with nested "usage": {"prompt_tokens": ..., "completion_tokens": ...}
# Print total tokens = prompt_tokens + completion_tokens
response = {
    "id": "resp_12345",
    "object": "text_completion",
    "usage": {
        "prompt_tokens": 50,
        "completion_tokens": 150
    }
}
total_tokens = response["usage"]["prompt_tokens"] + response["usage"]["completion_tokens"]
print(f"Total Tokens Used: {total_tokens}")
