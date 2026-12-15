"""Day 04 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Remove Duplicate Users
# Given user_ids = ["u1", "u2", "u1", "u3", "u2", "u4", "u3"]
# 1. Remove duplicates using a set
# 2. Print total entries vs unique users count
print("--- Exercise 1: Remove Duplicate Users ---")
user_ids = ["u1", "u2", "u1", "u3", "u2", "u4", "u3"]
# TODO: Write your code below
unique_ids = set(user_ids)
print(f"Unique IDs: {unique_ids}")
print(f"Count of Unique IDs: {len(unique_ids)}")


# Exercise 2: AI Model Profile Dictionary
# Create a dictionary `profile` with keys: "name", "role", "experience", "skills" (a list).
# 1. Update "experience"
# 2. Add a new key "target_role": "AI Engineer"
# 3. Print all keys and values using .items()
print("\n--- Exercise 2: AI Profile Dictionary ---")
# TODO: Write your code below
profile = {"name": "Alice", "role": "Data Scientist", "experience": 5, "skills": ["Python", "SQL", "Git"]}
profile["experience"] = 6
profile["target_role"] = "AI Engineer"
for key, value in profile.items():
    print(f"{key.capitalize()}: {value}")


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Skill Gap Finder (Sets)
# Given:
#   job_req = {"Python", "FastAPI", "PostgreSQL", "Docker", "RAG", "LangGraph"}
#   candidate = {"Python", "PostgreSQL", "TypeScript", "React"}
# Print:
#   1. Matched skills (intersection)
#   2. Skills to learn (difference)
print("\n--- Exercise 3: Skill Gap Finder ---")
job_req = {"Python", "FastAPI", "PostgreSQL", "Docker", "RAG", "LangGraph"}
candidate = {"Python", "PostgreSQL", "TypeScript", "React"}
# TODO: Write your code below
matched_skills = job_req & candidate
skills_to_learn = job_req - candidate
print(f"Matched Skills: {matched_skills}")
print(f"Skills to Learn: {skills_to_learn}")


# Exercise 4: Word Frequency Counter (Very common in NLP & interviews!)
# Given sentence = "ai is the future and ai will help developers build ai apps"
# Count how many times each word appears using a dictionary and .get().
# Example output: {'ai': 3, 'is': 1, ...}
print("\n--- Exercise 4: Word Frequency Counter ---")
sentence = "ai is the future and ai will help developers build ai apps"
# TODO: Write your code below
word_freq = {}
for word in sentence.split():
    word_freq[word] = word_freq.get(word, 0) + 1
print(f"Word Frequencies: {word_freq}")


# Exercise 5: LLM API Cost Estimator (List of Dicts)
# Given api_logs = [
#     {"model": "gpt-4o-mini", "tokens": 1200},
#     {"model": "gemini-flash", "tokens": 800},
#     {"model": "gpt-4o-mini", "tokens": 1500},
# ]
# Calculate total tokens used per model using a summary dictionary.
print("\n--- Exercise 5: LLM API Token Tracker ---")
api_logs = [
    {"model": "gpt-4o-mini", "tokens": 1200},
    {"model": "gemini-flash", "tokens": 800},
    {"model": "gpt-4o-mini", "tokens": 1500},
]
# TODO: Write your code below
token_summary = {}
for log in api_logs:
    model = log["model"]
    tokens = log["tokens"]
    token_summary[model] = token_summary.get(model, 0) + tokens
print(f"Token Summary: {token_summary}")
