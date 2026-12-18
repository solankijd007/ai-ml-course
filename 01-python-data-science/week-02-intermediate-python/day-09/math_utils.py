# Exercise 3: Create & Import Your Own Module
# 1. Create a new file `math_utils.py` inside this `day-09/` folder with two functions:
#       - `mean(numbers: list[float]) -> float`
#       - `accuracy_pct(correct: int, total: int) -> float`
#    Also add an `if __name__ == "__main__":` block inside `math_utils.py` to test it directly!
# 2. Import `mean` and `accuracy_pct` here in `exercises.py` and test them.

def mean(numbers: list[float]) -> float:
    """Calculate the mean (average) of a list of numbers."""
    if not numbers:
        raise ValueError("The list of numbers is empty.")
    return sum(numbers) / len(numbers)

def accuracy_pct(correct: int, total: int) -> float:
    """Calculate the accuracy percentage."""
    if total == 0:
        raise ValueError("Total count cannot be zero.")
    return (correct / total) * 100

if __name__ == "__main__":
    # Test the functions
    print(mean([1, 2, 3, 4, 5]))  # Expected: 3.0
    print(accuracy_pct(85, 100))   # Expected: 85.0