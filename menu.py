  ## For MENU ONLY
def main():
    while True:
        print("\n--- Expense tracker Menu ---")
        print("1. View Your balance")
        print("2. Add money to account")
        print("3. View expence history ")
        print("4. Record Expenses")
        print("5. Save ")
        print("6. Exit")

        choice = input("Enter your choice: ")
        
        if choice == "1":
                print("Your Balance is {display_current_balance}")

        elif choice == "2":
        
                print("How much money you want to add: ")

        elif choice == "3":
          
                print("Here is your expense history, choose which period: ")

        elif choice == "4":
           
            print("Expenses recorded.")

        elif choice == "5":
            print("Saved")

        elif choice == "6":
            print("Exiting. Goodbye!")
            break
        else:
            print("Invali`d choice.")
           
if __name__ == "__main__":
    main()
