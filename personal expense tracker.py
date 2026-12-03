import csv
import os
from datetime import date

FILE = "expenses.csv"

if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Category", "Amount"])


def add_expense():
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date.today(), category, amount])

    print("Expense added!")


def view_expenses():
    with open(FILE, "r") as f:
        print(f.read())


def total_expenses():
    total = 0

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            total += float(row["Amount"])

    print("Total expenses:", total)


def category_report():
    totals = {}

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            category = row["Category"]
            amount = float(row["Amount"])

            totals[category] = totals.get(category, 0) + amount

    for category, amount in totals.items():
        print(category, ":", amount)


while True:
    print("""
1. Add expense
2. View expenses
3. Total expenses
4. Category report
5. Exit
""")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        category_report()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")
