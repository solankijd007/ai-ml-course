"""Day 01 — Practice Exercises (Solve without looking at solutions).

Run this file in terminal:
    python exercises.py
Tip: Comment out earlier exercises while testing a specific one if using input().
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Personal Information
# Store Name, Age, City, Profession, and Is learning AI? (True/False)
# Display all information using print().
print("--- Exercise 1: Personal Information ---")
# TODO: Write your code below
print("Name: Jagdish Solanki")
print("Age: 29")
print("City: Una")
print("Profession: Software Engineer")
print("Is learning AI?: True")


# Exercise 2: Calculator
# Take two numbers as input and display Addition, Subtraction,
# Multiplication, and Division.
print("\n--- Exercise 2: Calculator ---")
# TODO: Write your code below
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print(f"Addition: {num1 + num2}")
print(f"Subtraction: {num1 - num2}")
print(f"Multiplication: {num1 * num2}")
if num2 != 0:
    print(f"Division: {num1 / num2}")
else:
    print("Division: Cannot divide by zero")


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Salary Calculator
# Input monthly salary of an employee.
# Calculate:
#   1. Annual salary
#   2. 10% annual bonus
#   3. Total annual salary including bonus
print("\n--- Exercise 3: Salary Calculator ---")
# TODO: Write your code below
montyly_salary = float(input("Enter monthly salary: "))
annual_salary = montyly_salary * 12
annual_bonus = annual_salary * 0.10
total_annual_salary = annual_salary + annual_bonus
print(f"Annual Salary: {annual_salary}")
print(f"Annual Bonus (10%): {annual_bonus}")
print(f"Total Annual Salary: {total_annual_salary}")


# Exercise 4: Temperature Converter
# Input Celsius temperature and convert to Fahrenheit.
# Formula: F = (C * 9 / 5) + 32
print("\n--- Exercise 4: Temperature Converter ---")
# TODO: Write your code below
celsius = float(input("Enter Celsius Temperature "))
fehrenheit = (celsius * 9 / 5) + 32
print(f"Fehrenheit Temperature : {fehrenheit}")


# Exercise 5: Data Type Checker
# Input name, age, and salary from user.
# Display their data types using type().
# Then convert age to int and salary to float and check types again.
print("\n--- Exercise 5: Data Type Checker ---")
# TODO: Write your code below
name = input("Enter your name: ")
age = input("Enter your age: ")
salary = input("Enter your salary: ")

print(f"Name: {name} (Type: {type(name)})")
print(f"Age: {age} (Type: {type(age)})")
print(f"Salary: {salary} (Type: {type(salary)})")

# Convert age to int and salary to float
age = int(age)
salary = float(salary)

print(f"Age (converted): {age} (Type: {type(age)})")
print(f"Salary (converted): {salary} (Type: {type(salary)})")
