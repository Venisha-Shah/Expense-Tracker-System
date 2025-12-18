# ===== Personal Expense Tracker =====

# List to store all expenses
expenses = []

# Function to add a new expense
def add_expense():
    date = input("Enter Date (DD-MM-YYYY): ")
    category = input("Enter Category (e.g., Food, Travel, Bills): ")
    while True:
        try:
            amount = float(input("Enter Amount: "))
            if amount < 0:
                print("Amount cannot be negative.")
            else:
                break
        except:
            print("Invalid input. Enter a number.")
    description = input("Enter Description (optional): ")
    
    # Store expense as a dictionary
    expense = {"date": date, "category": category, "amount": amount, "description": description}
    expenses.append(expense)
    print("Expense Added Successfully!\n")

# Function to view all expenses
def view_all_expenses():
    if not expenses:
        print("No expenses recorded.\n")
        return
    print("ID  Date        Category  Amount  Description")
    for idx, exp in enumerate(expenses, start=1):
        print(f"{idx}   {exp['date']}  {exp['category']}  {exp['amount']}  {exp['description']}")
    print()

# Function to view expenses by category
def view_by_category():
    category = input("Enter Category to view: ")
    found = False
    print("ID  Date        Category  Amount  Description")
    for idx, exp in enumerate(expenses, start=1):
        if exp["category"].lower() == category.lower():
            print(f"{idx}   {exp['date']}  {exp['category']}  {exp['amount']}  {exp['description']}")
            found = True
    if not found:
        print("No expenses found in this category.\n")
    else:
        print()

# Function to calculate total expenses
def calculate_total():
    if not expenses:
        print("No expenses recorded.\n")
        return
    total = 0
    category_totals = {}
    for exp in expenses:
        total += exp["amount"]
        if exp["category"] in category_totals:
            category_totals[exp["category"]] += exp["amount"]
        else:
            category_totals[exp["category"]] = exp["amount"]
    print(f"Total Expenses: {total}")
    print("Expenses by Category:")
    for cat, amt in category_totals.items():
        print(f"{cat}: {amt}")
    print()

# Function to update an expense
def update_expense():
    view_all_expenses()
    if not expenses:
        return
    try:
        idx = int(input("Enter Expense ID to update: ")) - 1
        if idx < 0 or idx >= len(expenses):
            print("Invalid ID!\n")
            return
        exp = expenses[idx]
        print("Leave blank if you don't want to change it.")
        date = input(f"Enter Date ({exp['date']}): ")
        category = input(f"Enter Category ({exp['category']}): ")
        amount_input = input(f"Enter Amount ({exp['amount']}): ")
        description = input(f"Enter Description ({exp['description']}): ")

        if date:
            exp["date"] = date
        if category:
            exp["category"] = category
        if amount_input:
            try:
                amount = float(amount_input)
                if amount >= 0:
                    exp["amount"] = amount
            except:
                print("Invalid amount entered. Keeping old value.")
        if description:
            exp["description"] = description
        print("Expense Updated Successfully!\n")
    except:
        print("Invalid input!\n")

# Function to delete an expense
def delete_expense():
    view_all_expenses()
    if not expenses:
        return
    try:
        idx = int(input("Enter Expense ID to delete: ")) - 1
        if idx < 0 or idx >= len(expenses):
            print("Invalid ID!\n")
            return
        del expenses[idx]
        print("Expense Deleted Successfully!\n")
    except:
        print("Invalid input!\n")

# Main Menu
def main_menu():
    while True:
        print("===== Personal Expense Tracker =====")
        print("1. Add New Expense")
        print("2. View All Expenses")
        print("3. View Expenses by Category")
        print("4. Calculate Total Expenses")
        print("5. Update Expense")
        print("6. Delete Expense")
        print("7. Exit")
        choice = input("Enter your choice (1-7): ")
        print()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_all_expenses()
        elif choice == "3":
            view_by_category()
        elif choice == "4":
            calculate_total()
        elif choice == "5":
            update_expense()
        elif choice == "6":
            delete_expense()
        elif choice == "7":
            print("Exiting Program. Goodbye!")
            break
        else:
            print("Invalid Choice! Try again.\n")

# Run the program
main_menu()