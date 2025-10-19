from .transaction import Transaction

class Income(Transaction):
    def __init__(self, amount: float, category: str = "Income", description: str = "", date=None):
        super().__init__(abs(amount), category, description, date)