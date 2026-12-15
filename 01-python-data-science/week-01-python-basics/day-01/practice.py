"""Day 01 — Concept Practice (Type & run each section yourself in VS Code).

Rule: Do NOT just copy-paste. Type the code manually, change values,
and observe the output using: python practice.py
"""

# 1. Variables (name, age, experience, is_developer)
# TODO: Create variables and print them
name = "Jagdish"
age = 30
experience = 5
is_developer = True
print(name)
print(age)
print(experience)
print(is_developer)


# 2. Basic Data Types (int, float, str, bool) + type()
# TODO: Print values and their types using type(...)
print(f"Name: {name} (Type: {type(name)})")
print(f"Age: {age} (Type: {type(age)})")
print(f"Experience: {experience} (Type: {type(experience)})")
print(f"Is Developer: {is_developer} (Type: {type(is_developer)})")


# 3. Type Conversion (int(), float(), str(), bool())
# TODO: Convert "30" -> int and "199.50" -> float, then verify with type()
age_str = "30"
salary_str = "199.50"
age = int(age_str)
salary = float(salary_str)
print(f"Age (converted): {age} (Type: {type(age)})")
print(f"Salary (converted): {salary} (Type: {type(salary)})")


# 4. Input and Output (remember: input() always returns str)
# TODO: Ask user for name and age, convert age to int, print age + 5
name = input("Enter your name: ")
age = int(input("Enter your age: "))
print(f"Name: {name}")
print(f"Age: {age + 5}")


# 5. Mathematical Operators (+, -, *, /, //, %, **)
# TODO: Try a = 20, b = 10 and test /, //, %, **
a = 20
b = 10
print(f"Addition: {a + b}")
print(f"Subtraction: {a - b}")
print(f"Multiplication: {a * b}")
print(f"Division: {a / b}")
print(f"Floor Division: {a // b}")
print(f"Modulus: {a % b}")
print(f"Exponentiation: {a ** b}")


# 6. String Formatting (f-string)
# TODO: Create a formatted message using f"..."
message = f"Hello, {name}! You are {age} years old."
print(message)
