from services.finance_manager import FinanceManager
from services.data_manager import DataManager

def show_menu():
    print(
        "\n=== Personal Finance Tracker ===\n"
        "1. Add income\n"
        "2. Add expense\n"
        "3. Show balance\n"
        "4. Show category summary\n"
        "5. Show all transactions\n"
        "6. Save and exit\n"
    )

def main():
    fm = FinanceManager()
    dm = DataManager()

    fm.transactions = dm.load()

    while True:
        show_menu()
        choice = input("\nChoose an option (1-6): ").strip()

        if choice == "1":
            try:
                amount = float(input("Enter income amount ($): "))
                category = input("Enter category: ")
                description = input("Description (optional): ")
                fm.add_income(amount, category, description)
            except ValueError:
                print("[!] Error: amount must be a number.")

        elif choice == "2":
            try:
                amount = float(input("Enter expense amount ($): "))
                category = input("Enter category: ")
                description = input("Description (optional): ")
                fm.add_expense(amount, category, description)
            except ValueError:
                print("[!] Error: amount must be a number.")

        elif choice == "3":
            print(f"\n Current balance ($) {fm.get_balance():.2f}")

        elif choice == "4":
            print("\n Summary by category ($):")
            summary = fm.get_summary_by_category()
            if not summary:
                print("No transactions yet.")
            else:
                for cat, total in summary.items():
                    print(f"  {cat}: {total:.2f}")

        elif choice == "5":
            print("\n All transactions:")
            if not fm.transactions:
                print("No transactions found.")
            else:
                for t in fm.transactions:
                    print(" -", t)

        elif choice == "6":
            dm.save(fm.transactions)
            print("\n Data saved. Goodbye!")
            break

        else:
            print("[!] Invalid choice. Please try again.")

if __name__ == "__main__":
    main()