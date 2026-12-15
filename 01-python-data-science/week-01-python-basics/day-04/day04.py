"""AI/ML Course - Day 4 Mini Project 04: Personal Expense Tracker.

Uses a list of dictionaries + category summary dictionary.
"""


def main() -> None:
    expenses: list[dict[str, object]] = []

    print("===== Personal Expense Tracker =====")

    while True:
        print("\n1. Add Expense")
        print("2. View All Expenses")
        print("3. Category-wise Summary")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            title = input("Expense description: ").strip()
            category = input("Category (Food/Travel/Bills/Learning): ").strip().title()
            amount = float(input("Amount (INR): "))
            expenses.append({"title": title, "category": category, "amount": amount})
            print(f"Saved: {title} | {category} | INR {amount:.2f}")

        elif choice == "2":
            if not expenses:
                print("No expenses recorded yet.")
                continue
            print("\n--- All Expenses ---")
            total = 0.0
            for idx, item in enumerate(expenses, start=1):
                amt = float(item["amount"])
                total += amt
                print(f"{idx}. {item['title']} [{item['category']}] -> INR {amt:.2f}")
            print(f"Total Spent: INR {total:.2f}")

        elif choice == "3":
            if not expenses:
                print("Add an expense first.")
                continue
            summary: dict[str, float] = {}
            for item in expenses:
                cat = str(item["category"])
                amt = float(item["amount"])
                summary[cat] = summary.get(cat, 0.0) + amt

            print("\n--- Category-wise Summary ---")
            for cat, cat_total in summary.items():
                print(f"{cat}: INR {cat_total:.2f}")

        elif choice == "4":
            print("Goodbye! Track your expenses daily.")
            break

        else:
            print("Invalid option. Please choose 1-4.")


if __name__ == "__main__":
    main()
