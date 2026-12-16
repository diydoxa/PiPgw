print ("Welcome to the program!")
class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, amount, category):
        self.expenses.append({"amount": amount, "category": category})

    def view_expenses(self):
        for expense in self.expenses:
            print(f"Amount: {expense['amount']}, Category: {expense['category']}")

print("Expense Tracker Initialized.")
tracker = ExpenseTracker()
add_expense = input("Would you like to add an expense? (yes/no): ").strip().lower()
if add_expense == "yes":
    amount = float(input("Enter the expense amount: "))
    category = input("Enter the expense category: ")
    tracker.add_expense(amount, category)
    print("Expense added successfully!")
