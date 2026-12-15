"""Day 02 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Even or Odd Checker
# Take an integer input from the user and print whether it is Even or Odd.



print("--- Exercise 1: Even or Odd ---")
# TODO: Write your code below
number = int(input("Enter your number: "))

if number % 2 == 0:
    print(f"{number} is even..")
else:
    print(f"{number} is odd..")


# Exercise 2: Multiplication Table
# Take a number n as input and print its multiplication table from 1 to 10
# using a for loop.
print("\n--- Exercise 2: Multiplication Table ---")
# TODO: Write your code below
table_number = int(input("Enter your number : "))
for num in range(1, 11):
    print(f"{table_number} * {num} = {table_number * num}")


# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Sum of Positive Numbers (while + break)
# Keep asking the user for numbers in a while loop.
# Stop when the user enters 0 (use break), and ignore negative numbers (use continue).
# Print the total sum of all positive numbers entered.
print("\n--- Exercise 3: Sum of Positive Numbers ---")
# TODO: Write your code below

total_sum = 0

while True:
    positive_num = int(input("Enter your number : "))
    if positive_num == 0:
        break
    if positive_num < 0:
        continue

    total_sum += positive_num

print(f"Total positive number sum is {total_sum}")



# Exercise 4: Login Attempt Limiter
# Set a secret PIN (e.g., "4321").
# Give the user maximum 3 attempts using a loop.
# If correct -> print "Access Granted" and stop.
# If wrong after 3 attempts -> print "Account Locked".
print("\n--- Exercise 4: Login Attempt Limiter ---")
# TODO: Write your code below
secret_pin = "4321"
attempts = 0

while attempts < 3:
    user_pin = input("Enter your PIN: ")
    if user_pin == secret_pin:
        print("Access Granted")
        break
    else:
        attempts += 1
        print(f"Wrong PIN. You have {3 - attempts} attempts left.")

if attempts == 3:
    print("Account Locked")

# Exercise 5: AI Model Accuracy Filter
# Given scores = [0.62, 0.91, 0.78, 0.85, 0.49, 0.94]
# Loop through the list and:
#   1. Print each score with "PASS" if >= 0.80 else "NEEDS TUNING"
#   2. Count how many models passed the 0.80 threshold
print("\n--- Exercise 5: AI Model Accuracy Filter ---")
scores = [0.62, 0.91, 0.78, 0.85, 0.49, 0.94]
# TODO: Write your code below
passed_models = 0

for score in scores:
    if score >= 0.80:
        print(f"{score} - PASS")
        passed_models += 1
    else:
        print(f"{score} - NEEDS TUNING")

print(f"Number of models that passed the threshold: {passed_models}")
