import json

def add_expense(expenses: list, amount: float, category: str, description: str) -> list:
    expenses.append(
        {
            "amount": amount,
            "category": category,
            "description": description
        }
    )
    return expenses


def get_expenses_by_category(expenses: list, category: str) -> list:
    return [expense for expense in expenses if expense["category"] == category]


def calculate_total(expenses: list) -> float:
    return sum(expense["amount"] for expense in expenses)


def save_expenses(expenses: list, file_path: str) -> None:
    with open(file_path, "w", encoding = "utf-8") as file:
        json.dump(expenses, file, indent=4)


def load_expenses(file_path: str) -> list:
    with open(file_path, "r", encoding = "utf-8") as file:
        return json.load(file)


def display_expenses(expenses: list) -> None:
    for expense in expenses:
        print(
            f"{expense['category']} | "
            f"{expense['description']} | "
            f"{expense['amount']:.2f}"
        )