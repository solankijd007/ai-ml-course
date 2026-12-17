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
class BankAccount:
    def __init__(self, owner, balance=0.0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited: ${amount:.2f}. New balance: ${self.balance:.2f}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew: ${amount:.2f}. New balance: ${self.balance:.2f}.")
        else:
            print("Insufficient balance.")

    def get_balance(self):
        return self.balance

bank_account = BankAccount("John Doe")
bank_account.deposit(100)
bank_account.withdraw(30)
print(bank_account.get_balance())  # Output: 70.0


# Exercise 2: Student Class with Grade Method
# Create a class `Student` with `name` and `marks` (list of numbers).
# Add methods:
#   - `average()` -> returns average marks
#   - `is_passed()` -> returns True if average >= 40 else False
#   - `__str__()` -> returns "<name>: Avg <avg> (<PASS/FAIL>)"
print("\n--- Exercise 2: Student Class ---")
# TODO: Write your code below
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks) if self.marks else 0

    def is_passed(self):
        return self.average() >= 40

    def __str__(self):
        avg = self.average()
        status = "PASS" if self.is_passed() else "FAIL"
        return f"{self.name}: Avg {avg:.2f} ({status})"

student = Student("Jagdish", [50, 60, 70])
print(student)  # Output: Jagdish: Avg 60.00 (PASS)


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: PromptTemplate Class (GenAI Pattern!)
# Create a class `PromptTemplate` with `template` (e.g., "Explain {topic} to a {level}").
# Add method `format(topic, level)` that returns the formatted string.
# Add `__str__` to show the template.
print("\n--- Exercise 3: PromptTemplate ---")
# TODO: Write your code below
class PromptTemplate:
    def __init__(self, template):
        self.template = template

    def format(self, **kwargs):
        return self.template.format(**kwargs)

    def __str__(self):
        return f"PromptTemplate: {self.template}"

prompt = PromptTemplate("Explain {topic} to a {level}.")
formatted_prompt = prompt.format(topic="machine learning", level="beginner")
print(formatted_prompt)  # Output: Explain machine learning to a beginner.
print(prompt)  # Output: PromptTemplate: Explain {topic} to a {level}.


# Exercise 4: Inheritance — Employee -> AIEngineer
# Create parent class `Employee(name, salary)` with method `annual_salary()`.
# Create child class `AIEngineer(Employee)` adding `bonus` (float) using `super().__init__()`.
# Override `annual_salary()` in `AIEngineer` to return `(salary * 12) + bonus`.
print("\n--- Exercise 4: Employee -> AIEngineer ---")
# TODO: Write your code below
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary * 12


class AIEngineer(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def annual_salary(self):
        return (self.salary * 12) + self.bonus

engineer = AIEngineer("jagdish", 8000, 5000)
print(engineer.annual_salary())  # Output: 101000


# Exercise 5: TokenUsageTracker Class
# Create a class `TokenUsageTracker` with:
#   - Attribute `logs` (empty list) and `price_per_1k` (default 0.002)
#   - Method `add_usage(tokens)` -> appends tokens to logs
#   - Method `total_tokens()` -> returns sum of logs
#   - Method `total_cost()` -> returns (total_tokens / 1000) * price_per_1k
print("\n--- Exercise 5: TokenUsageTracker ---")
# TODO: Write your code below
class TokenUsageTracker:
    def __init__(self, price_per_1k=0.002):
        self.logs = []
        self.price_per_1k = price_per_1k

    def add_usage(self, tokens):
        self.logs.append(tokens)

    def total_tokens(self):
        return sum(self.logs)

    def total_cost(self):
        return (self.total_tokens() / 1000) * self.price_per_1k

usage_tracker = TokenUsageTracker()
usage_tracker.add_usage(1500)
usage_tracker.add_usage(2500)
print(usage_tracker.total_tokens())  # Output: 4000
print(usage_tracker.total_cost())    # Output: 0.008
