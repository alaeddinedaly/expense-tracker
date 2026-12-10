# Expense Tracker CLI

A command-line expense tracker built with Python. It allows users to record expenses, filter them by category, calculate spending statistics, and persist their data using JSON.

## Features

- **Add expenses:** Record an amount, category, and description.
- **View expenses:** Display all recorded expenses.
- **Filter by category:** Retrieve expenses belonging to a specific category.
- **Total spending:** Calculate the total amount spent.
- **Category statistics:** Calculate spending totals for each category.
- **JSON persistence:** Save and load expenses between application sessions.

## Project Structure

```text
expense-tracker/
├── data/
│   └── expenses.json
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── expense_manager.py
│   └── statistics.py
├── tests/
│   ├── __init__.py
│   └── test_expense_manager.py
├── .gitignore
├── README.md
└── requirements.txt
```

## Requirements

- Python 3.10+
- pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/alaeddinedaly/expense-tracker.git
cd expense-tracker
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application from the project root:

```bash
python -m src.main
```

Choose an option from the interactive menu to manage expenses.

Expenses are stored in `data/expenses.json` and can be saved and loaded across sessions.

## Running Tests

Run the test suite:

```bash
python -m pytest -v
```

## Concepts Practiced

- Python functions and modules
- Lists and dictionaries
- List comprehensions
- Dictionary aggregation
- File handling
- JSON serialization and deserialization
- CLI development
- Unit testing with pytest

## License

This project is open-source and available under the MIT License.
