"""AI/ML Course - Day 6 Mini Project 06: Persistent Daily Study Logger.

Combines functions, file reading/writing (`with open`), list comprehension,
and exception handling (`try/except`).
"""

from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent / "study_log.txt"


def add_entry() -> None:
    topic = input("Topic studied today: ").strip()
    if not topic:
        print("Topic cannot be empty.")
        return

    try:
        hours = float(input("Hours practiced: "))
    except ValueError:
        print("Invalid number! Please enter hours like 2 or 3.5.")
        return

    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{topic} | {hours:.1f} hrs\n")
    print("Entry saved to study_log.txt!")


def view_entries() -> None:
    try:
        with LOG_FILE.open("r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("No log file found yet. Add your first study entry!")
        return

    if not lines:
        print("Log file is empty.")
        return

    print("\n--- Saved Study Logs ---")
    for idx, entry in enumerate(lines, start=1):
        print(f"{idx}. {entry}")


def main() -> None:
    print("===== Daily Study Logger (File-Backed) =====")

    while True:
        print("\n1. Add Study Log")
        print("2. View All Logs")
        print("3. Exit")
        choice = input("Choose option (1-3): ").strip()

        if choice == "1":
            add_entry()
        elif choice == "2":
            view_entries()
        elif choice == "3":
            print("Saved & closed. Great job today!")
            break
        else:
            print("Invalid choice. Enter 1-3.")


if __name__ == "__main__":
    main()
