from models.income import Income
from models.expense import Expense

class FinanceManager:
    def __init__(self):
        self.transactions = []

    def add_income(self, amount: float, category: str, description: str = ""):
        income = Income(amount, category, description)
        self.transactions.append(income)
        print(f"[+] Income added ($): {income}")

    def add_expense(self, amount: float, category: str, description: str = ""):
        expense = Expense(amount, category, description)
        self.transactions.append(expense)
        print(f"[-] Expense added ($): {expense}")

    def get_balance(self) -> float:
        return sum(t.amount for t in self.transactions)

    def get_summary_by_category(self) -> dict:
        summary = {}
        for t in self.transactions:
            summary[t.category] = summary.get(t.category, 0) + t.amount
        return summary