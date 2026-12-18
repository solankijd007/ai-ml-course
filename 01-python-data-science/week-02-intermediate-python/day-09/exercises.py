"""Day 09 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""
import random
import datetime as dt
from math_utils import mean, accuracy_pct
import pathlib as p
import sys
# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Random Dataset Sampler (`random` module)
# Given dataset = ["row1", "row2", "row3", "row4", "row5", "row6"]
# 1. Use `random.sample(dataset, 3)` to pick 3 unique random rows
# 2. Use `random.shuffle(...)` on a copy of dataset and print it
print("--- Exercise 1: Random Dataset Sampler ---")
dataset = ["row1", "row2", "row3", "row4", "row5", "row6"]
# TODO: Write your code below
random_sample = random.sample(dataset, 3)
print("Random Sample:", random_sample)
shuffled_dataset = dataset.copy()
random.shuffle(shuffled_dataset)
print("Shuffled Dataset:", shuffled_dataset)



# Exercise 2: Study Streak Date Calculator (`datetime` module)
# 1. Print today's date in YYYY-MM-DD format
# 2. Use `datetime.timedelta(days=180)` to calculate your 6-month course completion target date!
print("\n--- Exercise 2: Course Target Date ---")
# TODO: Write your code below
today = dt.date.today()
target_date = today + dt.timedelta(days=180)
print("Today's Date:", today)
print("Target Date:", target_date)

# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Create & Import Your Own Module
# 1. Create a new file `math_utils.py` inside this `day-09/` folder with two functions:
#       - `mean(numbers: list[float]) -> float`
#       - `accuracy_pct(correct: int, total: int) -> float`
#    Also add an `if __name__ == "__main__":` block inside `math_utils.py` to test it directly!
# 2. Import `mean` and `accuracy_pct` here in `exercises.py` and test them.
print("\n--- Exercise 3: Custom Module Import ---")
# TODO: Write your code below (after creating math_utils.py)
print("Mean:", mean([1, 2, 3, 4, 5]))
print("Accuracy Percentage:", accuracy_pct(85, 100))

# Exercise 4: Inspect Project Files with `pathlib`
# Use `Path(__file__).parent` to list all `.py` files in `day-09/` using `.glob("*.py")`.
# Print each filename cleanly (`file.name`).
print("\n--- Exercise 4: Pathlib File Scanner ---")
# TODO: Write your code below
for file in p.Path(__file__).parent.glob("*.py"):
    print(file.name)


# Exercise 5: Virtual Environment & `pip` Check (Run via `sys` & terminal)
# Print `sys.executable` (verify it points inside `.venv`!) and `sys.version`.
# Also practice in terminal:
#   pip list
#   pip install requests   (preparing for Day 12 APIs!)
print("\n--- Exercise 5: Verify Active .venv ---")
# TODO: Write your code below

print("Python Executable:", sys.executable)
print("Python Version:", sys.version)
