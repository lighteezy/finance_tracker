from datetime import datetime

class Transaction:
    def __init__(self, amount: float, category: str, description: str = "", date: datetime = None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date or datetime.now()

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date.isoformat()
        }

    @classmethod
    def from_dict(cls, data: dict):
        from datetime import datetime
        return cls(
            amount=data["amount"],
            category=data["category"],
            description=data.get("description", ""),
            date=datetime.fromisoformat(data["date"])
        )

    def __repr__(self):
        return f"{self.date.strftime('%Y-%m-%d')} | {self.category}: {self.amount} ({self.description})"