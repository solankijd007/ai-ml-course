"""Day 08 — OOP: Classes, Objects, and Inheritance: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Basic Class & Object (__init__ and self)
# TODO: Create a class `Developer` with name, role, and skills (list)
# Add a method `introduce()` that prints name and role

class Developer:
    def __init__(self, name, role, skills):
        self.name = name
        self.role = role
        self.skills = skills

    def introduce(self):
        print(f"Hi, I'm {self.name}, and I'm a {self.role}.")

intermediate_dev = Developer("Alice", "Intermediate Developer", ["Python", "JavaScript"])
intermediate_dev.introduce()  # Output: Hi, I'm Alice, and I'm a

# 2. Instance Methods & __str__
# TODO: Create a class `Dataset` with name and rows (int)
# Add __str__ so print(ds) displays "Dataset: <name> (<rows> rows)"
class Dataset:
    def __init__(self, name, rows):
        self.name = name
        self.rows = rows

    def __str__(self):
        return f"Dataset: {self.name} ({self.rows} rows)"

ds = Dataset("Sales Data", 1000)
print(ds)  # Output: Dataset: Sales Data (1000 rows)

# 3. Class Attribute vs Instance Attribute
# TODO: Add a class attribute `platform = "GitHub"` inside a `Project` class
# Create two objects and print both instance and class attributes
class Project:
    platform = "GitHub"  # Class attribute

    def __init__(self, name, description):
        self.name = name  # Instance attribute
        self.description = description  # Instance attribute

project1 = Project("Data Analysis", "Analyze sales data")
project2 = Project("Web Scraper", "Scrape product data")

print(project1.platform)  # Output: GitHub
print(project2.platform)  # Output: GitHub
print(project1.name)  # Output: Data Analysis
print(project2.name)  # Output: Web Scraper


# 4. Inheritance & super()
# TODO: Create parent class `Model` (name, version) and child class `LLMModel(Model)` (context_window)
# Use super().__init__(name, version) in LLMModel
class Model:
    def __init__(self, name, version):
        self.name = name
        self.version = version


class LLMModel(Model):
    def __init__(self, name, version, context_window):
        super().__init__(name, version)
        self.context_window = context_window




# 5. Method Overriding
# TODO: Define `predict(self, data)` in parent class and override it in child class
class Model_1:
    def __init__(self, name, version):
        self.name = name
        self.version = version

    def predict(self, data):
        return f"Predicting with {self.name} v{self.version} on data: {data}"

class LLMModel_1(Model_1):
    def __init__(self, name, version, context_window):
        super().__init__(name, version)
        self.context_window = context_window

    def predict(self, data):
        return f"Predicting with {self.name} v{self.version} (Context Window: {self.context_window}) on data: {data}"

llm_model = LLMModel_1("GPT-4", "1.0", 2048)
print(llm_model.predict("Sample input"))  # Output: Predicting with GPT-4

