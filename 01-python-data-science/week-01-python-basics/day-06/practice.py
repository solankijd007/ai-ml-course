"""Day 06 — List Comprehension, Exceptions, and File I/O: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. List Comprehension (Transform + Filter)
# TODO: Create nums = [1, 2, 3, 4, 5, 6]
# Make a list of squares for even numbers only using list comprehension
nums = [1, 2, 3, 4, 5, 6]
print([x**2 for x in nums if x % 2 == 0])  # Output: [4, 16, 36]


# 2. String Cleaning with List Comprehension
# TODO: Clean raw_topics = ["  Python ", " ML ", "  RAG  "] -> strip + lower in 1 line
row_topics = ["  Python ", " ML ", "  RAG  "]
cleaned_topics = [topic.strip().lower() for topic in row_topics]
print(f"Cleaned Topics: {cleaned_topics}")  # Output: ['python', 'ml', 'rag']

# 3. Exception Handling (ValueError & ZeroDivisionError)
# TODO: Take an integer input safely using try/except and divide 100 by it
try:
    user_input = int(input("Enter an integer to divide 100 by: "))
    result = 100 / user_input
    print(f"Result: {result}")
except ValueError:
    print("Invalid input! Please enter a valid integer.")
except ZeroDivisionError:
    print("Cannot divide by zero! Please enter a non-zero integer.")
else: 
    print(f"Division successful: 100 / {user_input} = {result}")
finally:
    print("Execution completed.")


# 4. File Writing & Appending (with open)
# TODO: Write 2 lines to "sample_log.txt" ("w"), then append 1 more line ("a")
with open("sample_log.txt", "w", encoding="utf-8") as f:
    f.write("Log Entry 1: This is the first log line.\n")
    f.write("Log Entry 2: This is the second log line.\n")

with open("sample_log.txt", "a", encoding="utf-8") as f:
    f.write("Log Entry 3: This is the third log line.\n")


# 5. File Reading + FileNotFoundError Handling
# TODO: Read "sample_log.txt" safely with try/except FileNotFoundError
try:
    with open("sample_log.txt", "r", encoding="utf-8") as f:
        content = f.read()
        print("File Content:\n", content)
except FileNotFoundError:
    print("File not found! Please ensure 'sample_log.txt' exists.")
