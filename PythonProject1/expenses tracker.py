import csv
from datetime import datetime

FILENAME = "expenses.csv"


def add_expense():
    item = input("What did you buy? ")
    category = input("Category (e.g. food, transport, misc): ")
    try:
        amount = float(input("How much did it cost? £"))
    except ValueError:
        print("Invalid amount.")
        return

    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILENAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([date, item, category, amount])

    print("Expense added!\n")


def view_expenses():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            print("\nYour Expenses:\n")
            total = 0
            for row in reader:
                date, item, category, amount = row
                print(f"{date} - {item} (£{amount}) [{category}]")
                total += float(amount)
            print(f"\nTotal Spent: £{round(total, 2)}\n")
    except FileNotFoundError:
        print("No expenses found yet.\n")


def category_totals():
    try:
        with open(FILENAME, "r") as file:
            reader = csv.reader(file)
            categories = {}
            for row in reader:
                _, _, category, amount = row
                amount = float(amount)
                if category not in categories:
                    categories[category] = amount
                else:
                    categories[category] += amount

            print("\nSpending by Category:")
            for cat, amt in categories.items():
                print(f"{cat.capitalize()}: £{round(amt, 2)}")
            print()
    except FileNotFoundError:
        print(" No data found.\n")


def main():
    print("=== Personal Finance Tracker ===\n")
    while True:
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Totals by Category")
        print("4. Exit\n")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_totals()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()