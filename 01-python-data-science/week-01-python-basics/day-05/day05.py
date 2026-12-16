"""AI/ML Course - Day 5 Mini Project 05: Modular Calculator.

Built using dedicated functions, type hints, and safe division handling.
"""


def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float | None:
    if b == 0:
        return None
    return a / b


def power(a: float, b: float) -> float:
    return a ** b


def main() -> None:
    operations = {
        "1": ("+", add),
        "2": ("-", subtract),
        "3": ("*", multiply),
        "4": ("/", divide),
        "5": ("**", power),
    }

    print("===== Modular Python Calculator =====")

    while True:
        print("\n1. Add (+)")
        print("2. Subtract (-)")
        print("3. Multiply (*)")
        print("4. Divide (/)")
        print("5. Power (**)")
        print("6. Exit")

        choice = input("Choose operation (1-6): ").strip()

        if choice == "6":
            print("Calculator closed.")
            break

        if choice not in operations:
            print("Invalid choice. Enter 1-6.")
            continue

        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        symbol, func = operations[choice]
        result = func(num1, num2)

        if result is None:
            print("Error: Cannot divide by zero.")
        else:
            print(f"Result: {num1} {symbol} {num2} = {result:.4f}".rstrip("0").rstrip("."))


if __name__ == "__main__":
    main()
