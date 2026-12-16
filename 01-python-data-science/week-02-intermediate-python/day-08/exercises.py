"""Day 08 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: BankAccount Class
# Create a class `BankAccount` with:
#   - Attributes: `owner` (str), `balance` (float, default 0.0)
#   - Method `deposit(amount)` -> adds to balance (if amount > 0)
#   - Method `withdraw(amount)` -> subtracts if enough balance, else prints "Insufficient balance"
#   - Method `get_balance()` -> returns current balance
print("--- Exercise 1: BankAccount ---")
# TODO: Write your code below


# Exercise 2: Student Class with Grade Method
# Create a class `Student` with `name` and `marks` (list of numbers).
# Add methods:
#   - `average()` -> returns average marks
#   - `is_passed()` -> returns True if average >= 40 else False
#   - `__str__()` -> returns "<name>: Avg <avg> (<PASS/FAIL>)"
print("\n--- Exercise 2: Student Class ---")
# TODO: Write your code below


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: PromptTemplate Class (GenAI Pattern!)
# Create a class `PromptTemplate` with `template` (e.g., "Explain {topic} to a {level}").
# Add method `format(topic, level)` that returns the formatted string.
# Add `__str__` to show the template.
print("\n--- Exercise 3: PromptTemplate ---")
# TODO: Write your code below


# Exercise 4: Inheritance — Employee -> AIEngineer
# Create parent class `Employee(name, salary)` with method `annual_salary()`.
# Create child class `AIEngineer(Employee)` adding `bonus` (float) using `super().__init__()`.
# Override `annual_salary()` in `AIEngineer` to return `(salary * 12) + bonus`.
print("\n--- Exercise 4: Employee -> AIEngineer ---")
# TODO: Write your code below


# Exercise 5: TokenUsageTracker Class
# Create a class `TokenUsageTracker` with:
#   - Attribute `logs` (empty list) and `price_per_1k` (default 0.002)
#   - Method `add_usage(tokens)` -> appends tokens to logs
#   - Method `total_tokens()` -> returns sum of logs
#   - Method `total_cost()` -> returns (total_tokens / 1000) * price_per_1k
print("\n--- Exercise 5: TokenUsageTracker ---")
# TODO: Write your code below
