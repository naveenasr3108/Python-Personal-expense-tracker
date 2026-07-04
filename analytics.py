from manager import FinanceManager


class Analytics:
    """
    Performs financial analysis using data
    provided by FinanceManager.
    """

    def __init__(self):
        self.manager = FinanceManager()

    def expense_by_category(self):
        """
        Returns a dictionary containing
        total expenses for each category.
        """

        categories = {}

        for transaction in self.manager.get_transactions():

            if transaction["type"] == "Expense":

                category = transaction["category"]
                amount = transaction["amount"]

                categories[category] = (
                    categories.get(category, 0) + amount
                )

        return categories

    def income_by_category(self):
        """
        Returns a dictionary containing
        total income for each category.
        """

        categories = {}

        for transaction in self.manager.get_transactions():

            if transaction["type"] == "Income":

                category = transaction["category"]
                amount = transaction["amount"]

                categories[category] = (
                    categories.get(category, 0) + amount
                )

        return categories

    def summary(self):
        """
        Returns overall financial summary.
        """

        return {
            "income": self.manager.total_income(),
            "expense": self.manager.total_expense(),
            "savings": self.manager.savings(),
            "budget": self.manager.get_budget(),
            "budget_left": self.manager.remaining_budget()
        }