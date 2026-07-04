class Transaction:
    """
    Represents a single financial transaction.
    """

    def __init__(self, transaction_type, amount, category, description, date):
        self.transaction_type = transaction_type
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date

    def to_dict(self):
        return {
            "type": self.transaction_type,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }


class Budget:
    """
    Stores and manages the monthly budget.
    """

    def __init__(self, monthly_budget=0):
        self.monthly_budget = monthly_budget

    def update_budget(self, amount):
        self.monthly_budget = amount

    def get_budget(self):
        return self.monthly_budget