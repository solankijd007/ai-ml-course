"""Day 02 — Python Conditions and Loops: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Comparison Operators (==, !=, >, <, >=, <=)
# TODO: Compare two numbers (e.g., accuracy = 0.85, threshold = 0.80) and print results
accuracy = 0.85
threshold = 0.80

print(f"Accuracy: {accuracy}")
print(f"Threshold: {threshold}")
print(f"Accuracy > Threshold: {accuracy > threshold}")
print(f"Accuracy >= Threshold: {accuracy >= threshold}")
print(f"Accuracy < Threshold: {accuracy < threshold}")
print(f"Accuracy <= Threshold: {accuracy <= threshold}")
print(f"Accuracy == Threshold: {accuracy == threshold}")
print(f"Accuracy != Threshold: {accuracy != threshold}")

# 2. if / elif / else (Grade System: >=90 A, >=75 B, >=50 C, else Fail)
# TODO: Take marks input and print the grade
marks = float(input("Enter your marks: "))

if marks >= 90:
    grade = "A"
elif marks >= 75:
    grade = "B"
elif marks >= 50:
    grade = "C"
else:
    grade = "Fail"

print(f"Your grade is: {grade}")

# 3. Logical Operators (and, or, not)
# Example: Eligible for ML project if python_done == True and attendance >= 75
# TODO: Test and, or, not conditions
python_done = True
attendance = 80


# 4. for loop & range()
# TODO: Print numbers 1 to 10, then print only even numbers using range(2, 11, 2)
# TODO: Loop through a list of AI tools: ["Python", "NumPy", "Pandas", "PyTorch"]
for num in range(2, 11, 2):
    print(num)

tools = ["Python", "NumPy", "Pandas", "PyTorch"]
for tool in tools:
    print(tool)


# 5. while loop
# TODO: Simulate 5 training epochs (epoch = 1 while epoch <= 5)
epoch = 1

while epoch <= 5:
    print(f"Running epoch {epoch}")
    epoch += 1


# 6. break and continue
# TODO: Loop 1 to 10 -> skip 5 (continue) and stop at 8 (break)
for num in range(1, 11):
    if num == 5:
        continue

    if num == 8:
        break

    print(num)
