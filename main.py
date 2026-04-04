print("This is CLI expense tracker at work")

expenses = []

def add_expense():
    amount = float(input("enter your expense amount: "))
    category = input("enter the category of the expense: ")
    expenses.append({"amount": f"${amount:.2f}", "category": category})

def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return
    for idx, expense in enumerate(expenses, start=1):
        print(f"{idx}. Amount: {expense['amount']}, Category: {expense['category']}")

def main():
    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            print("Exiting the expense tracker. Goodbye!")
            break
        else:
            print("Invalid option, please try again.")

if __name__ == "__main__":
    main()
    

