import matplotlib.pyplot as plt
from analytics import Analytics


analytics = Analytics()


def show_income_vs_expense():
    """
    Display a bar chart comparing
    Income, Expense and Savings.
    """

    summary = analytics.summary()

    labels = ["Income", "Expense", "Savings"]
    values = [
        summary["income"],
        summary["expense"],
        summary["savings"]
    ]

    plt.figure(figsize=(7, 5))
    plt.bar(labels, values)

    plt.title("Income vs Expense")
    plt.xlabel("Financial Summary")
    plt.ylabel("Amount (₹)")

    plt.tight_layout()
    plt.show()


def show_expense_chart():
    """
    Display expense distribution
    category-wise.
    """

    data = analytics.expense_by_category()

    if not data:
        return

    plt.figure(figsize=(6, 6))

    plt.pie(
        data.values(),
        labels=data.keys(),
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Expense Distribution by Category")

    plt.tight_layout()
    plt.show()


def show_income_chart():
    """
    Display income distribution
    category-wise.
    """

    data = analytics.income_by_category()

    if not data:
        return

    plt.figure(figsize=(6, 6))

    plt.pie(
        data.values(),
        labels=data.keys(),
        autopct="%1.1f%%",
        startangle=90
    )

    plt.title("Income Distribution by Category")

    plt.tight_layout()
    plt.show()