"""Day 05 — Functions and Arguments: Concept Practice.

Type each section manually in VS Code and run:
    python practice.py
"""

# 1. Basic Function & return vs print
# TODO: Write a function calculate_percentage(obtained, total) that RETURNS percentage
def calculate_percentage(obtained, total):
    percentage = (obtained / total) * 100
    return percentage

print(calculate_percentage(45, 50)) # Example usage


# 2. Returning Multiple Values
# TODO: Write a function analyze_scores(scores) that returns (min_score, max_score, avg_score)
def analyze_scores(scores):
    min_score = min(scores)
    max_score = max(scores)
    avg_score = sum(scores) / len(scores)
    return min_score, max_score, avg_score

print(analyze_scores([85, 90, 78, 92, 88])) # Example usage

# 3. Default & Keyword Arguments
# TODO: Write a function build_prompt(question, system_role="AI Tutor", temperature=0.2)
# Call it once with defaults and once overriding temperature & system_role using keyword args
def build_prompt(question, system_role="AI Tutor", temperature=0.2):
    prompt = f"System Role: {system_role}\nTemperature: {temperature}\nQuestion: {question}"
    return prompt

print(build_prompt("Explain recursion.")) # Using default arguments
print(build_prompt("Explain recursion.", system_role="Advanced AI", temperature=0.5))


# 4. *args and **kwargs
# TODO: Write average_all(*args) to return average of any number of arguments
# TODO: Write log_experiment(**kwargs) to print all key=value pairs
def average_all(*args):
    if args:
        return sum(args) / len(args)
    return 0

def log_experiment(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} = {value}")

log_experiment(accuracy=0.85, loss=0.15, epoch=10) # Example usage
print(average_all(10, 20, 30, 40)) # Example usage


# 5. Type Hints & Docstrings
# TODO: Write a function is_model_ready(accuracy: float, min_acc: float = 0.80) -> bool
def is_model_ready(accuracy: float, min_acc: float = 0.80) -> bool:
    return accuracy >= min_acc

print(is_model_ready(0.85)) # Example usage
print(is_model_ready(0.75)) # Example usage
