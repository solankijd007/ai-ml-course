"""Day 06 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Temperatures Converter (List Comprehension)
# Given celsius_list = [0, 20, 37, 100]
# Convert all values to Fahrenheit in ONE line using list comprehension.
# Formula: (c * 9 / 5) + 32
print("--- Exercise 1: List Comprehension Temperatures ---")
celsius_list = [0, 20, 37, 100]
# TODO: Write your code below
fahrenheit_list = [(c * 9 / 5) + 32 for c in celsius_list]
print(f"Fahrenheit List: {fahrenheit_list}")  # Output: [32.0, 68.0, 98.6, 212.0]


# Exercise 2: Filter High-Confidence Predictions
# Given predictions = [0.45, 0.88, 0.92, 0.61, 0.79, 0.95]
# Use list comprehension to create `confident` containing scores >= 0.80.
print("\n--- Exercise 2: High-Confidence Predictions ---")
predictions = [0.45, 0.88, 0.92, 0.61, 0.79, 0.95]
# TODO: Write your code below
confident = [score for score in predictions if score >= 0.80]
print(f"Confident Predictions: {confident}")  # Output: [0.88, 0.92, 0.95]


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Safe Integer Input Loop (try/except)
# Keep asking the user for an integer until they enter a valid one.
# Catch ValueError and print "Invalid input, try again!".
# Once valid, print the square of that number and break.
print("\n--- Exercise 3: Safe Integer Input ---")
# TODO: Write your code below
while True:
    try:
        user_input = int(input("Enter an integer: "))
        print(f"The square of {user_input} is {user_input ** 2}.")
        break
    except ValueError:
        print("Invalid input, try again!")
    


# Exercise 4: Write & Read AI Notes File
# 1. Create/write a file named "my_ai_notes.txt" with 3 lines about what you learned this week.
# 2. Read the file back using `with open(..., "r")` and print line count + each line numbered.
print("\n--- Exercise 4: Write & Read AI Notes ---")
# TODO: Write your code below
from pathlib import Path
notes_file = Path(__file__).resolve().parent / "my_ai_notes.txt"
with open(notes_file, "w", encoding="utf-8") as f:
    f.write("1. Learned about Python basics and data types.\n")
    f.write("2. Practiced list comprehensions and exception handling.\n")
    f.write("3. Explored file I/O operations in Python.\n")

with open(notes_file, "r", encoding="utf-8") as f:
    lines = f.readlines()
    print(f"Total Lines: {len(lines)}")
    for i, line in enumerate(lines, start=1):
        print(f"Line {i}: {line.strip()}")


# Exercise 5: Safe File Reader Function
# Write a function `read_file_safe(filename)` that:
#   - Tries to open and return the file text
#   - Catches FileNotFoundError and returns "File not found!"
# Test it with "my_ai_notes.txt" AND a non-existent file "missing_file.txt".
print("\n--- Exercise 5: Safe File Reader ---")
# TODO: Write your code below
def read_file_safe(filename: str) -> str:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "File not found!"

print(read_file_safe(notes_file))  # type: ignore # Should print the content of my_ai_notes.txt
print(read_file_safe("missing_file.txt"))  # Should print "File not found!"