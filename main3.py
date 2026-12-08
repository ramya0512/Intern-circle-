
import csv
import os
from collections import defaultdict

# PERSONAL EXPENSE TRACKER

expenses = [
    {"date": "2026-12-01", "category": "Food", "amount": 150},
    {"date": "2026-12-02", "category": "Travel", "amount": 100},
    {"date": "2026-12-03", "category": "Shopping", "amount": 500},
    {"date": "2026-12-04", "category": "Education", "amount": 200},
    {"date": "2026-12-05", "category": "Food", "amount": 100}
]


# MODULE 1: SAVE EXPENSES TO CSV

def save_expenses():

    with open("expenses.csv", "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=["date", "category", "amount"]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print("\nExpenses saved successfully!")
    print("File: expenses.csv")


# MODULE 2: DISPLAY ALL EXPENSES

def view_expenses():

    print("\n===== ALL EXPENSES =====")

    for expense in expenses:
        print(
            expense["date"],
            "|",
            expense["category"],
            "| Rs.",
            expense["amount"]
        )


# MODULE 3: CATEGORY-WISE EXPENSES

def category_expenses():

    print("\n===== CATEGORY-WISE EXPENSES =====")

    category_total = defaultdict(int)

    for expense in expenses:
        category_total[expense["category"]] += expense["amount"]

    for category, amount in category_total.items():
        print(category, ":", "Rs.", amount)


# MODULE 4: TOTAL EXPENSES

def total_expenses():

    total = sum(expense["amount"] for expense in expenses)

    print("\n===== TOTAL EXPENSES =====")
    print("Total Expenses: Rs.", total)


# MODULE 5: READ CSV FILE

def read_csv():

    print("\n===== CSV FILE DETAILS =====")

    with open("expenses.csv", "r") as file:

        reader = csv.DictReader(file)

        for row in reader:
            print(row)


# MAIN FUNCTION

def main():

    print("==============================")
    print(" PERSONAL EXPENSE TRACKER")
    print("==============================")

    view_expenses()

    category_expenses()

    total_expenses()

    save_expenses()

    read_csv()

    print("\n===== PROGRAM COMPLETED =====")
    print("Thank you!")


main()
