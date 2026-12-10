def calculate_category_totals(expenses: list) -> dict:
    totals = {}

    for expense in expenses:
        category = expense["category"]

        if category not in totals:
            totals[category] = 0

        totals[category] += expense["amount"]

    return totals