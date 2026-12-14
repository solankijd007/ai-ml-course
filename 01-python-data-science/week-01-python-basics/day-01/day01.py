"""AI/ML Course - Day 1 Mini Project 01: Student Performance Analyzer."""


def main() -> None:
    print("===== Student Performance Analyzer =====")

    # Student information
    name = input("Enter student name: ")

    # Subject marks
    maths = float(input("Enter Maths marks: "))
    science = float(input("Enter Science marks: "))
    english = float(input("Enter English marks: "))

    # Calculate total, average, and percentage
    total = maths + science + english
    average = total / 3
    percentage = (total / 300) * 100

    # Display result
    print("\n===== Student Report =====")
    print(f"Student Name: {name}")
    print(f"Total Marks: {total}")
    print(f"Average Marks: {average:.2f}")
    print(f"Percentage: {percentage:.2f}%")


if __name__ == "__main__":
    main()
