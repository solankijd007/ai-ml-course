"""AI/ML Course - Day 3 Mini Project 03: Student Marks Management System.

Uses lists, loops, conditions, and string formatting to manage student records.
"""


def main() -> None:
    students: list[str] = []
    marks: list[float] = []

    print("===== Student Marks Management System =====")

    while True:
        print("\n1. Add Student")
        print("2. View All Students")
        print("3. Class Statistics (Avg / High / Low)")
        print("4. Search Student")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip().title()
            score = float(input("Enter marks (0-100): "))
            students.append(name)
            marks.append(score)
            print(f"Added: {name} ({score})")

        elif choice == "2":
            if not students:
                print("No student records yet.")
                continue
            print("\n--- All Students ---")
            for idx in range(len(students)):
                print(f"{idx + 1}. {students[idx]} -> {marks[idx]:.2f}")

        elif choice == "3":
            if not marks:
                print("Add at least one student first.")
                continue
            avg = sum(marks) / len(marks)
            highest = max(marks)
            lowest = min(marks)
            topper = students[marks.index(highest)]
            print("\n--- Class Statistics ---")
            print(f"Total Students: {len(students)}")
            print(f"Average Marks : {avg:.2f}")
            print(f"Highest Marks : {highest:.2f} ({topper})")
            print(f"Lowest Marks  : {lowest:.2f}")

        elif choice == "4":
            query = input("Enter name to search: ").strip().lower()
            found = False
            for idx in range(len(students)):
                if query in students[idx].lower():
                    print(f"Found -> {students[idx]}: {marks[idx]:.2f}")
                    found = True
            if not found:
                print("Student not found.")

        elif choice == "5":
            print("Exiting. Keep practicing!")
            break

        else:
            print("Invalid choice. Please enter 1-5.")


if __name__ == "__main__":
    main()
