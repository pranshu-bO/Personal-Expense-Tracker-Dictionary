import json
from datetime import date

FILE_NAME = "expenses.json"


def load_data():
    # read old data from file
    try:
        f = open(FILE_NAME, "r")
        data = json.load(f)
        f.close()
        return data
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        print("File is broken, starting fresh")
        return {}


def save_data(expenses):
    # save data to file
    try:
        f = open(FILE_NAME, "w")
        json.dump(expenses, f, indent=4)
        f.close()
    except OSError:
        print("Could not save the file")


def get_amount():
    # ask until user gives a correct number
    while True:
        try:
            amount = float(input("Amount: "))
            if amount <= 0:
                print("Amount should be more than 0")
                continue
            return amount
        except ValueError:
            print("Please enter a number")


def add_expense(expenses):
    category = input("Category (food, travel etc): ").strip().lower()
    if category == "":
        print("Category cannot be empty")
        return

    amount = get_amount()
    note = input("Note: ").strip()

    entry = {"amount": amount, "note": note, "date": str(date.today())}

    # make new list if category is new
    if category not in expenses:
        expenses[category] = []
    expenses[category].append(entry)

    save_data(expenses)
    print("Expense added")


def view_all(expenses):
    if len(expenses) == 0:
        print("No expenses yet")
        return

    for category in expenses:
        print("\n" + category.upper())
        number = 1
        for item in expenses[category]:
            print(number, "-", item["amount"], "|", item["date"], "|", item["note"])
            number += 1


def view_category(expenses):
    category = input("Category: ").strip().lower()
    try:
        items = expenses[category]
    except KeyError:
        print("Category not found")
        return

    number = 1
    for item in items:
        print(number, "-", item["amount"], "|", item["date"], "|", item["note"])
        number += 1


def show_total(expenses):
    if len(expenses) == 0:
        print("No expenses yet")
        return

    grand_total = 0
    print("\nTotal per category")
    for category in expenses:
        total = 0
        for item in expenses[category]:
            total += item["amount"]
        grand_total += total
        print(category, ":", total)

    print("All together:", grand_total)


def delete_expense(expenses):
    category = input("Category: ").strip().lower()
    try:
        items = expenses[category]
        number = int(input("Which number to delete: "))
        removed = items.pop(number - 1)

        # remove category if it is empty now
        if len(items) == 0:
            del expenses[category]

        save_data(expenses)
        print("Deleted", removed["amount"])
    except KeyError:
        print("Category not found")
    except ValueError:
        print("Please enter a number")
    except IndexError:
        print("That number does not exist")


def main():
    expenses = load_data()

    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add expense")
        print("2. View all")
        print("3. View by category")
        print("4. Show total")
        print("5. Delete expense")
        print("6. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_all(expenses)
        elif choice == "3":
            view_category(expenses)
        elif choice == "4":
            show_total(expenses)
        elif choice == "5":
            delete_expense(expenses)
        elif choice == "6":
            print("Bye!")
            break
        else:
            print("Wrong choice, try again")


try:
    main()
except KeyboardInterrupt:
    print("\nProgram stopped")