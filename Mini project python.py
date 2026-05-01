expenses = {}

def add_expense():
    category = input("Enter category (Food, Travel, Bills, etc): ")
    amount = float(input("Enter amount: "))
    if category in expenses:
        expenses[category] += amount
    else:
        expenses[category] = amount
    print("Expense added successfully!\n")

def view_expenses():
    print("\n--- Expenses ---")
    total = 0
    for category, amount in expenses.items():
        print(category, ":", amount)
        total += amount
    print("Total Spending:", total)
    print()

def visualize_expenses():
    print("\n--- Expense Visualization ---")
    for category, amount in expenses.items():
        print(category, ":", "*" * int(amount / 10))
    print()

while True:
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Visualize Spending")
    print("4. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        visualize_expenses()
    elif choice == '4':
        print("Exiting...")
        break
    else:
        print("Invalid choice!\n")
