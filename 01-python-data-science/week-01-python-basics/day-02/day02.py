"""AI/ML Course - Day 2 Mini Project 02: Multi-Student Grade Analyzer.

Upgrade of Day 1:
- Uses a loop to process multiple students
- Uses if/elif/else to assign grades and Pass/Fail status
- Tracks class highest percentage and pass count
"""


def get_grade(percentage: float) -> str:
    """Return letter grade based on percentage."""
    if percentage >= 90:
        return "A+"
    elif percentage >= 75:
        return "A"
    elif percentage >= 60:
        return "B"
    elif percentage >= 40:
        return "C"
    return "F"


def main() -> None:
    print("===== Multi-Student Grade Analyzer =====")
    count = int(input("How many students do you want to analyze? "))

    if count <= 0:
        print("Number of students must be greater than 0.")
        return

    highest_percentage = 0.0
    topper_name = ""
    passed_count = 0

    for i in range(1, count + 1):
        print(f"\n--- Student {i} ---")
        name = input("Enter student name: ")
        maths = float(input("Enter Maths marks (0-100): "))
        science = float(input("Enter Science marks (0-100): "))
        english = float(input("Enter English marks (0-100): "))

        total = maths + science + english
        percentage = (total / 300) * 100
        grade = get_grade(percentage)
        status = "PASS" if percentage >= 40 else "FAIL"

        if status == "PASS":
            passed_count += 1
        if percentage > highest_percentage:
            highest_percentage = percentage
            topper_name = name

        print(f"Result -> {name}: {percentage:.2f}% | Grade: {grade} | Status: {status}")

    print("\n===== Class Summary =====")
    print(f"Total Students: {count}")
    print(f"Passed: {passed_count} | Failed: {count - passed_count}")
    print(f"Topper: {topper_name} ({highest_percentage:.2f}%)")


if __name__ == "__main__":
    main()
