"""Day 05 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Celsius to Fahrenheit Function
# Write a function `celsius_to_fahrenheit(celsius)` that RETURNS Fahrenheit value.
# Formula: (celsius * 9 / 5) + 32
# Test it with 0, 37, and 100.
print("--- Exercise 1: Temperature Function ---")
# TODO: Write your code below
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit

print(celsius_to_fahrenheit(0))    # Expected: 32.0
print(celsius_to_fahrenheit(37))   # Expected: 98.6
print(celsius_to_fahrenheit(100))  # Expected: 212.0


# Exercise 2: Even-Odd & Square Helper
# Write a function `check_number(n)` that returns "Even" or "Odd".
# Test it in a loop for numbers [3, 8, 15, 22].
print("\n--- Exercise 2: Even or Odd Function ---")
# TODO: Write your code below
def check_number(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

# test the function with the specified numbers
for num in [3, 8, 15, 22]:
    print(f"{num} is {check_number(num)}")


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: LLM API Cost Calculator (Default Arguments)
# Write a function `estimate_cost(tokens, price_per_1k=0.002)`:
#   - Returns (tokens / 1000) * price_per_1k
# Call it once with default price_per_1k, and once with price_per_1k=0.01.
print("\n--- Exercise 3: LLM API Cost Calculator ---")
# TODO: Write your code below
def estimate_cost(tokens, price_per_1k=0.002):
    cost = (tokens / 1000) * price_per_1k
    return cost

print(estimate_cost(1500))  # Using default price_per_1k
print(estimate_cost(1500, price_per_1k=0.01))


# Exercise 4: Text Cleaner Function (Returning Multiple Values)
# Write a function `analyze_text(text)` that:
#   1. Strips and lowercases the text
#   2. Splits it into words
#   3. Returns (cleaned_text, word_count)
# Test it with "   Build Practical AI Agents with Python   ".
print("\n--- Exercise 4: Text Analyzer Function ---")
# TODO: Write your code below
def analyze_text(text):
    cleaned_text = text.strip().lower()
    words = cleaned_text.split()
    word_count = len(words)
    return cleaned_text, word_count

cleaned, count = analyze_text("   Build Practical AI Agents with Python   ")
print(f"Cleaned text: '{cleaned}'")
print(f"Word count: {count}")

# Exercise 5: Flexible ML Metrics Logger (*args and **kwargs)
# Write a function `log_run(model_name, *scores, **params)` that:
#   - Prints model_name
#   - Calculates and prints average of `*scores` (if scores exist)
#   - Prints each hyperparameter from `**params`
# Call: log_run("RandomForest", 0.84, 0.87, 0.89, n_estimators=100, max_depth=8)
print("\n--- Exercise 5: Flexible ML Metrics Logger ---")
# TODO: Write your code below
def log_run(model_name, *scores, **params):
    print(f"Model Name: {model_name}")
    if scores:
        avg_score = sum(scores) / len(scores)
        print(f"Average Score: {avg_score:.4f}")
    else:
        print("No scores provided.")

    if params:
        print("Hyperparameters:")
        for key, value in params.items():
            print(f"  {key}: {value}")

log_run("RandomForest", 0.84, 0.87, 0.89, n_estimators=100, max_depth=8)
