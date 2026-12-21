"""Day 15 — Practice Exercises (Solve without looking at solutions).

Run in terminal:
    python exercises.py
"""
import numpy as np

# ==========================================
# Level 1 - Easy
# ==========================================

# Exercise 1: Array Creation & Reshaping
# 1. Create a NumPy array of numbers from 1 to 12 using `np.arange(1, 13)`
# 2. Reshape it into a (3, 4) matrix
# 3. Print its `.shape`, `.ndim`, and the second row (`matrix[1]`)
print("--- Exercise 1: Array Creation & Reshape ---")
# TODO: Write your code below
matrix = np.arange(1, 13).reshape(3, 4)
print(f"Shape: {matrix.shape}")
print(f"Dimensions: {matrix.ndim}")
print(f"Second row: {matrix[1]}")

# Exercise 2: Vectorized Temperature Converter
# Given `celsius = np.array([0, 15, 25, 37, 100])`
# Convert ALL values to Fahrenheit in ONE vectorized expression (no loops!).
# Print values above 75°F using boolean filtering.
print("\n--- Exercise 2: Vectorized Temperature & Filter ---")
# TODO: Write your code below
celsius = np.array([0, 15, 25, 37, 100])
fahrenheit = (celsius * 9/5) + 32
print(f"Fahrenheit values: {fahrenheit}")
print(f"Values above 75°F: {fahrenheit[fahrenheit > 75]}")

# ==========================================
# Level 2 - Medium
# ==========================================

# Exercise 3: Student Marks Matrix (`axis=0` vs `axis=1`)
# Given a (3, 3) matrix (3 students x 3 subjects: Maths, Science, English):
#   marks = np.array([
#       [85, 90, 78],
#       [70, 65, 80],
#       [92, 88, 95],
#   ])
# Calculate and print:
#   1. Average score of EACH student (`axis=1`)
#   2. Average score of EACH subject (`axis=0`)
#   3. Overall highest mark and standard deviation (`np.std`)
print("\n--- Exercise 3: Student Marks Matrix ---")
# TODO: Write your code below
marks = np.array([
    [85, 90, 78],
    [70, 65, 80],
    [92, 88, 95],
])
student_avg = marks.mean(axis=1)
subject_avg = marks.mean(axis=0)
highest_mark = marks.max()
std_dev = np.std(marks)
print(f"Average score of each student: {student_avg}")
print(f"Average score of each subject: {subject_avg}")
print(f"Overall highest mark: {highest_mark}")
print(f"Standard deviation of marks: {std_dev}")


# Exercise 4: Feature Normalization (Min-Max Scaling — Real ML Step!)
# Given `raw_salaries = np.array([25000, 50000, 75000, 100000])`
# Scale values to `[0, 1]` using the Min-Max formula:
#   scaled = (x - x.min()) / (x.max() - x.min())
# Print the normalized array.
print("\n--- Exercise 4: Min-Max Feature Scaling ---")
# TODO: Write your code below
raw_salaries = np.array([25000, 50000, 75000, 100000])
scaled_salaries = (raw_salaries - raw_salaries.min()) / (raw_salaries.max() - raw_salaries.min())
print(f"Normalized Salaries: {scaled_salaries}")


# Exercise 5: Dot Product & Cosine Similarity
# Given two embedding vectors:
#   doc_a = np.array([0.8, 0.2, 0.9])
#   doc_b = np.array([0.7, 0.3, 0.85])
# Compute their dot product (`np.dot`) and cosine similarity:
#   np.dot(doc_a, doc_b) / (np.linalg.norm(doc_a) * np.linalg.norm(doc_b))
print("\n--- Exercise 5: Cosine Similarity ---")
# TODO: Write your code below
doc_a = np.array([0.8, 0.2, 0.9])
doc_b = np.array([0.7, 0.3, 0.85])
dot_product = np.dot(doc_a, doc_b)
cosine_similarity = dot_product / (np.linalg.norm(doc_a) * np.linalg.norm(doc_b))
print(f"Dot Product: {dot_product}")
print(f"Cosine Similarity: {cosine_similarity}")
