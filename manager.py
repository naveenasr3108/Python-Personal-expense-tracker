from datetime import datetime

from models import Transaction
from storage import load_data, save_data


class FinanceManager:
    """
    Handles all business logic related to
    transactions and budget management.
    """

    def add_income(self, amount, category, description):
        data = load_data()

        transaction = Transaction(
            transaction_type="Income",
            amount=float(amount),
            category=category.strip(),
            description=description.strip(),
            date=datetime.now().strftime("%d-%m-%Y")
        )

        data["transactions"].append(transaction.to_dict())

        save_data(data)

    def add_expense(self, amount, category, description):
        data = load_data()

        transaction = Transaction(
            transaction_type="Expense",
            amount=float(amount),
            category=category.strip(),
            description=description.strip(),
            date=datetime.now().strftime("%d-%m-%Y")
        )

        data["transactions"].append(transaction.to_dict())

        save_data(data)

    def get_transactions(self):
        data = load_data()
        return data["transactions"]

    def set_budget(self, budget):
        data = load_data()

        data["budget"] = float(budget)

        save_data(data)

    def get_budget(self):
        data = load_data()
        return data["budget"]

    def total_income(self):
        return sum(
            transaction["amount"]
            for transaction in self.get_transactions()
            if transaction["type"] == "Income"
        )

    def total_expense(self):
        return sum(
            transaction["amount"]
            for transaction in self.get_transactions()
            if transaction["type"] == "Expense"
        )

    def savings(self):
        return self.total_income() - self.total_expense()

    def remaining_budget(self):
        return self.get_budget() - self.total_expense()
    
    def delete_transaction(self, index):
        data = load_data()

        if 0 <= index < len(data["transactions"]):
            data["transactions"].pop(index)
            save_data(data)