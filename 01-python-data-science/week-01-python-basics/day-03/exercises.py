"""Day 03 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Text Cleaner (Prompt Preprocessing)
# Given raw_prompt = "   What is   Machine Learning?   "
# 1. Remove leading/trailing spaces using strip()
# 2. Convert to lowercase
# 3. Split into a list of words and print total word count
print("--- Exercise 1: Text Cleaner ---")
raw_prompt = "   What is   Machine Learning?   "
# TODO: Write your code below
cleaned_prompt = raw_prompt.strip().lower()
words = cleaned_prompt.split()
print(f"Cleaned Prompt: {cleaned_prompt}")
print(f"Word Count: {len(words)}")


# Exercise 2: Shopping / Skill List Manager
# Start with skills = ["Python", "SQL", "Git"]
# 1. Append "FastAPI" and "Docker"
# 2. Remove "Git"
# 3. Print final list and total number of skills
print("\n--- Exercise 2: Skill List Manager ---")
skills = ["Python", "SQL", "Git"]
# TODO: Write your code below
skills.append("FastAPI")
skills.append("Docker")
skills.remove("Git")
print(f"Final Skills List: {skills}")
print(f"Total Number of Skills: {len(skills)}")


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Dynamic Marks Analyzer
# Ask the user to enter 5 subject marks in a loop and store them in a list.
# Print:
#   - Full list of marks
#   - Sorted marks (highest to lowest)
#   - Average marks
print("\n--- Exercise 3: Dynamic Marks Analyzer ---")
# TODO: Write your code below
marks = []
for i in range(5):
    mark = float(input(f"Enter mark for subject {i+1}: "))
    marks.append(mark)

print(f"Full list of marks: {marks}")
print(f"Sorted marks (highest to lowest): {sorted(marks, reverse=True)}")
print(f"Average marks: {sum(marks)/len(marks)}")


# Exercise 4: Filter Passing Scores into a New List
# Given scores = [35, 78, 92, 40, 28, 85, 61]
# Create an empty list `passed = []`
# Loop through `scores` and append only scores >= 40 into `passed`.
# Print `passed` and how many students failed.
print("\n--- Exercise 4: Filter Passing Scores ---")
scores = [35, 78, 92, 40, 28, 85, 61]
# TODO: Write your code below
passed = []
for score in scores:
    if score >= 40:
        passed.append(score)

print(f"Passed Scores: {passed}")
print(f"Number of Students who Failed: {len(scores) - len(passed)}")


# Exercise 5: Tuple Unpacking (Dataset Split Info)
# Given dataset_split = ("customer_churn.csv", 7000, 5600, 1400)
# Unpack into filename, total_rows, train_rows, test_rows.
# Print train percentage and test percentage using f-strings.
print("\n--- Exercise 5: Tuple Unpacking ---")
dataset_split = ("customer_churn.csv", 7000, 5600, 1400)
# TODO: Write your code below
filename, total_rows, train_rows, test_rows = dataset_split
print(f"Train Percentage: {train_rows/total_rows*100:.2f}%")
print(f"Test Percentage: {test_rows/total_rows*100:.2f}%")
