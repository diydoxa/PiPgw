print ("Welcome to the program!")
class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, amount, category):
        self.expenses.append({"amount": amount, "category": category})

    def view_expenses(self):
        for expense in self.expenses:
            print(f"Amount: {expense['amount']}, Category: {expense['category']}")

print("test")
