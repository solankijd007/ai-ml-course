"""Day 03 — Strings, Lists, and Tuples: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. String Indexing & Slicing
# TODO: Create word = "Artificial", print first char, last char, slice [0:4], and reverse [::-1]
word = "Artificial"
print(word[0])  # First character
print(word[-1])  # Last character
print(word[0:4])  # Slice from index 0 to 3
print(word[::-1])  # Reverse the string

# 2. String Methods (strip, lower, upper, replace, split, join)
# TODO: Clean raw_text = "  Learning Python for AI/ML  " and split into words
raw_text = "  Learning Python for AI/ML  "

cleaned_text = raw_text.strip()
words = cleaned_text.split()
print(words)


# 3. Lists: Create, Index, Slice, Modify
# TODO: Create a list of 5 AI skills, print first, last, slice [1:4], and update one item
ai_skills = ["Machine Learning", "Deep Learning", "Natural Language Processing", "Computer Vision", "Reinforcement Learning"]
print(ai_skills[0])  # First skill
print(ai_skills[-1])  # Last skill
print(ai_skills[1:4])  # Slice from index 1 to 3
ai_skills[2] = "Data Science"  # Update one item
print(ai_skills)

# 4. List Methods & Built-in Functions (append, remove, pop, sort, len, sum, min, max)
# TODO: Create scores = [72, 88, 95, 64, 81], add 90, remove 64, sort descending, print avg
scores = [72, 88, 95, 64, 81]
scores.append(90)  # Add 90
scores.remove(64)  # Remove 64
scores.sort(reverse=True)  # Sort descending
print(scores)
print(sum(scores) / len(scores))  # Print average

# 5. Tuples & Unpacking
# TODO: Create model_info = ("ResNet50", 224, 0.94), unpack into name, img_size, accuracy
model_info = ("ResNet50", 224, 0.94)
name, img_size, accuracy = model_info
print(name, img_size, accuracy)
