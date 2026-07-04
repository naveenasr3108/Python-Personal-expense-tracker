def get_summary(data):
    """
    Calculating total income, expense, savings,and remaining budget.
    """

    income = 0
    expense = 0

    transactions = data["transactions"]
    budget = data["budget"]

    for transaction in transactions:

        if transaction["type"] == "Income":
            income += transaction["amount"]

        elif transaction["type"] == "Expense":
            expense += transaction["amount"]

    savings = income - expense
    budget_left = budget - expense

    return {
        "income": income,
        "expense": expense,
        "savings": savings,
        "budget_left": budget_left
    }