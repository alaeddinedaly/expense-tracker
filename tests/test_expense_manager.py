
from src.expense_manager import save_expenses, load_expenses

from src.expense_manager import (
    add_expense,
    get_expenses_by_category,
    calculate_total
)


def test_add_expense():
    expenses = []

    result = add_expense(expenses, 45, "Food", "Lunch")

    assert len(result) == 1
    assert result[0]["amount"] == 45
    assert result[0]["category"] == "Food"


def test_get_expenses_by_category():
    expenses = [
        {"amount": 45, "category": "Food", "description": "Lunch"},
        {"amount": 100, "category": "Transport", "description": "Taxi"}
    ]

    result = get_expenses_by_category(expenses, "Food")

    assert len(result) == 1
    assert result[0]["description"] == "Lunch"
    assert len(expenses) == 2


def test_calculate_total():
    expenses = [
        {"amount": 45, "category": "Food"},
        {"amount": 100, "category": "Transport"}
    ]

    assert calculate_total(expenses) == 145

from src.statistics import calculate_category_totals


def test_calculate_category_totals():
    expenses = [
        {"amount": 45, "category": "Food"},
        {"amount": 100, "category": "Transport"},
        {"amount": 20, "category": "Food"}
    ]

    result = calculate_category_totals(expenses)

    assert result == {
        "Food": 65,
        "Transport": 100
    }



def test_save_and_load_expenses(tmp_path):
    expenses = [
        {"amount": 45, "category": "Food", "description": "Lunch"},
        {"amount": 100, "category": "Transport", "description": "Taxi"}
    ]

    file_path = tmp_path / "expenses.json"

    save_expenses(expenses, str(file_path))
    loaded = load_expenses(str(file_path))

    assert loaded == expenses