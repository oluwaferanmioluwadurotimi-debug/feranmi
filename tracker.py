import json
import subprocess

def load_expenses():
    try:
        with open("expenses.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

def save_expenses():
    with open("expenses.json", "w") as file:
        json.dump(expenses, file, indent=4)

expenses = load_expenses()
        

def add_expense():
    name = input("Enter expense name: ").strip()

    if not name.replace(" ", "").isalpha():
        print("Invalid expense name. Please enter letters only.")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Invalid amount. Please enter an amount greater than zero.")
            return

    except ValueError:
        print("Invalid amount. Please enter numbers only.")
        return    

    expense = {
        "name": name,
        "amount": amount
    }

    expenses.append(expense)

    save_expenses()

    print("Expense added successfully!")

    while True:
        choice = input("Do you want to add another expense? (y/n): ").lower()

        if choice == "y":
            add_expense()
            break

        elif choice == "n":
            break

        else:
            print("Invalid input. Please enter 'y' or 'n'.")



def view_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    print("\n--- EXPENSES ---")

    for number, expense in enumerate(expenses, 1):
        print(f"{number}. {expense['name']} - #{expense['amount']}")

def view_total():
    total = 0

    for expense in expenses:
        total = total + expense["amount"]

    print(f"Total expenses: #{total}")

def delete_expenses():
    if not expenses:
        print("No expenses recorded.")
        return

    view_expenses()

    try:
        number = int(input("Enter the expense number to delete: "))

        if number < 1 or number > len(expenses):
            print("Invalid expense number.")
            return

    except ValueError:
        print("Invalid input. Please enter a number.")
        return

    deleted_expense = expenses.pop(number - 1)

    save_expenses()

    print(f"{deleted_expense['name']} deleted successfully")


while True:

    print("\n--- EXPENSE TRACKER ---")
    print("1. Add expense")
    print("2. View expenses")
    print("3. View total")
    print("4. Delete expenses")
    print("5. Exit")

    valid_choices = ["1", "2", "3", "4", "5"]

    choice = input("Choose an option: ").strip()
    subprocess.run("clear")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        view_total()

    elif choice == "4":
        delete_expenses()

    elif choice == "5":
        print("Exit!")
        break

    else:
        if choice not in valid_choices:
            print("Invalid option. Please choose 1, 2, 3, 4, 5")
    
    




