
from src.expense_manager import (
    add_expense,
    get_expenses_by_category,
    calculate_total,
    save_expenses,
    load_expenses,
    display_expenses
)

from src.statistics import calculate_category_totals


DATA_FILE = "data/expenses.json"
expenses = load_expenses(DATA_FILE)


def main():
    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Filter by category")
        print("4. View total spending")
        print("5. View spending by category")
        print("6. Save expenses")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = float(input("Amount: "))
            category = input("Category: ")
            description = input("Description: ")

            add_expense(expenses, amount, category, description)
            print("Expense added successfully!")

        elif choice == "2":
            display_expenses(expenses)

        elif choice == "3":
            category = input("Category: ")
            filtered = get_expenses_by_category(expenses, category)
            display_expenses(filtered)

        elif choice == "4":
            total = calculate_total(expenses)
            print(f"Total spending: {total:.2f}")

        elif choice == "5":
            totals = calculate_category_totals(expenses)

            for category, amount in totals.items():
                print(f"{category}: {amount:.2f}")

        elif choice == "6":
            save_expenses(expenses, DATA_FILE)
            print("Expenses saved successfully!")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
