import json
from models.transaction import Transaction

class DataManager:
    def __init__(self, filename: str = "data/transactions.json"):
        self.filename = filename

    def save(self, transactions):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump([t.to_dict() for t in transactions], f, indent=4, ensure_ascii=False)
        print(f"[+] Data saved in  {self.filename}")

    def load(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                return [Transaction.from_dict(item) for item in data]
        except FileNotFoundError:
            print("[!] Error finding data file...")
            return []