import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import StringVar, messagebox

from finance import get_summary
from storage import load_data, save_data
from charts import show_income_vs_expense
from manager import FinanceManager


class BudgetIQGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("BudgetIQ - Personal Finance Manager")
        self.root.geometry("950x650")

        #BACKGROUND
        self.root.configure(bg="#d9f2ff")

        self.manager = FinanceManager()

        #Load data safely
        self.data = load_data()

        if "transactions" not in self.data:
            self.data["transactions"] = []
        if "budget" not in self.data:
            self.data["budget"] = 0

        self.transactions = self.data["transactions"]

        # Variables
        self.type_var = StringVar(value="Income")
        self.amount_var = StringVar()
        self.category_var = StringVar()
        self.desc_var = StringVar()
        self.budget_var = StringVar(value=str(self.data["budget"]))
        self.status_var = StringVar()

        self.build_ui()
        self.refresh_summary()
        self.refresh_table()

    # ---------------- UI ---------------- #

    def build_ui(self):

        ttk.Label(
            self.root,
            text="BudgetIQ - Personal Finance Manager",
            font=("Helvetica", 26, "bold"),
            bootstyle="primary"
        ).pack(pady=15)

        self.build_summary_cards()
        self.build_transaction_form()
        self.build_budget_section()
        self.build_table()
        self.build_buttons()
        self.build_status()

    # ---------------- SUMMARY ---------------- #

    def build_summary_cards(self):
        frame = ttk.Frame(self.root)
        frame.pack(fill=X, padx=15, pady=10)

        self.income_lbl = ttk.Label(frame, text="Income: ₹0",
                                    bootstyle="success",
                                    font=("Arial", 14, "bold"))
        self.expense_lbl = ttk.Label(frame, text="Expense: ₹0",
                                     bootstyle="danger",
                                     font=("Arial", 14, "bold"))
        self.savings_lbl = ttk.Label(frame, text="Savings: ₹0",
                                     bootstyle="info",
                                     font=("Arial", 14, "bold"))
        self.budget_lbl = ttk.Label(frame, text="Budget Left: ₹0",
                                    bootstyle="warning",
                                    font=("Arial", 14, "bold"))

        self.income_lbl.pack(side=LEFT, padx=15)
        self.expense_lbl.pack(side=LEFT, padx=15)
        self.savings_lbl.pack(side=LEFT, padx=15)
        self.budget_lbl.pack(side=LEFT, padx=15)

    # ---------------- FORM ---------------- #

    def build_transaction_form(self):
        frame = ttk.Labelframe(self.root, text="Add Transaction", padding=15)
        frame.pack(fill=X, padx=15, pady=10)

        ttk.Label(frame, text="Type").grid(row=0, column=0)
        ttk.Combobox(frame, textvariable=self.type_var,
                     values=["Income", "Expense"],
                     state="readonly",
                     width=15).grid(row=0, column=1)

        ttk.Label(frame, text="Amount").grid(row=0, column=2)
        ttk.Entry(frame, textvariable=self.amount_var, width=18).grid(row=0, column=3)

        ttk.Label(frame, text="Category").grid(row=1, column=0, pady=5)
        ttk.Entry(frame, textvariable=self.category_var, width=18).grid(row=1, column=1)

        ttk.Label(frame, text="Description").grid(row=1, column=2)
        ttk.Entry(frame, textvariable=self.desc_var, width=18).grid(row=1, column=3)

        ttk.Button(frame, text="Add Transaction",
                   bootstyle="success",
                   command=self.add_transaction).grid(row=2, column=1, pady=10)

    # ---------------- BUDGET ---------------- #

    def build_budget_section(self):
        frame = ttk.Labelframe(self.root, text="Monthly Budget", padding=10)
        frame.pack(fill=X, padx=15, pady=5)

        ttk.Entry(frame, textvariable=self.budget_var, width=20).pack(side=LEFT, padx=10)

        ttk.Button(frame, text="Save Budget",
                   bootstyle="primary",
                   command=self.save_budget).pack(side=LEFT)

    # ---------------- TABLE ---------------- #

    def build_table(self):
        frame = ttk.Labelframe(self.root, text="Transactions")
        frame.pack(fill=BOTH, expand=True, padx=15, pady=10)

        columns = ("Type", "Amount", "Category", "Description")

        self.table = ttk.Treeview(frame, columns=columns, show="headings")

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=180)

        self.table.pack(fill=BOTH, expand=True)

    # ---------------- BUTTONS ---------------- #

    def build_buttons(self):
        frame = ttk.Frame(self.root)
        frame.pack(pady=10)

        ttk.Button(frame, text="View Chart",
                   bootstyle="info",
                   command=self.show_chart).pack(side=LEFT, padx=10)

        ttk.Button(frame, text="Delete Selected",
                   bootstyle="danger",
                   command=self.delete_transaction).pack(side=LEFT, padx=10)

    # ---------------- STATUS ---------------- #

    def build_status(self):
        ttk.Label(self.root, textvariable=self.status_var,
                  bootstyle="secondary").pack(pady=5)

    # ---------------- LOGIC ---------------- #

    def add_transaction(self):
        try:
            amount = float(self.amount_var.get().strip())

            self.transactions.append({
                "type": self.type_var.get(),
                "amount": amount,
                "category": self.category_var.get().strip(),
                "description": self.desc_var.get().strip()
            })

            save_data(self.data)

            self.status_var.set("✔ Transaction added")

            self.clear_inputs()
            self.refresh_summary()
            self.refresh_table()

        except:
            messagebox.showerror("Error", "Enter valid amount")

    def save_budget(self):
        try:
            self.data["budget"] = float(self.budget_var.get())
            save_data(self.data)

            self.status_var.set("✔ Budget saved")
            self.refresh_summary()

        except:
            messagebox.showerror("Error", "Invalid budget")

    def delete_transaction(self):
        selected = self.table.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a transaction")
            return

        index = self.table.index(selected[0])

        del self.transactions[index]
        save_data(self.data)

        self.refresh_table()
        self.refresh_summary()

        self.status_var.set("✔ Deleted")

    # ---------------- REFRESH ---------------- #

    def refresh_summary(self):
        summary = get_summary(self.data)

        self.income_lbl.config(text=f"Income: ₹{summary['income']}")
        self.expense_lbl.config(text=f"Expense: ₹{summary['expense']}")
        self.savings_lbl.config(text=f"Savings: ₹{summary['savings']}")
        self.budget_lbl.config(text=f"Budget Left: ₹{summary['budget_left']}")

    def refresh_table(self):
        for row in self.table.get_children():
            self.table.delete(row)

        for t in self.transactions:
            self.table.insert("", "end", values=(
                t["type"], t["amount"], t["category"], t["description"]
            ))

    # ---------------- CHART ---------------- #

    def show_chart(self):
        show_income_vs_expense()

    # ---------------- CLEAR ---------------- #

    def clear_inputs(self):
        self.type_var.set("Income")
        self.amount_var.set("")
        self.category_var.set("")
        self.desc_var.set("")