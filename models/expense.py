from .transaction import Transaction

class Expense(Transaction):
    def __init__(self, amount: float, category: str = "Expense", description: str = "", date=None):
        super().__init__(-abs(amount), category, description, date)