import csv
import os
from datetime import datetime

FILE_NAME = "transactions.csv"


# Create CSV file if it does not exist
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Type", "Category", "Amount"])


# Add a new transaction
def add_transaction():
    print("\n--- Add Transaction ---")

    date = input("Enter date (YYYY-MM-DD): ")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Please use YYYY-MM-DD format.")
        return

    transaction_type = input(
        "Enter type (Income/Expense): "
    ).strip().capitalize()

    if transaction_type not in ["Income", "Expense"]:
        print("Invalid type! Enter Income or Expense.")
        return

    category = input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty.")
        return

    try:
        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater than 0.")
            return

    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            date,
            transaction_type,
            category,
            amount
        ])

    print("Transaction added successfully!")


# View all transactions
def view_transactions():
    print("\n--- All Transactions ---")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)

        for row in reader:
            print(" | ".join(row))


# Show monthly summary
def monthly_summary():
    print("\n--- Monthly Summary ---")

    month = input("Enter month (YYYY-MM): ")

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Invalid month! Please use YYYY-MM format.")
        return

    total_income = 0
    total_expense = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            if row["Date"].startswith(month):

                amount = float(row["Amount"])

                if row["Type"] == "Income":
                    total_income += amount

                elif row["Type"] == "Expense":
                    total_expense += amount

    balance = total_income - total_expense

    print("\nSummary for:", month)
    print("Total Income  :", total_income)
    print("Total Expense :", total_expense)
    print("Balance       :", balance)


# Export transactions to another CSV file
def export_csv():
    export_file = "expense_report.csv"

    with open(FILE_NAME, "r") as source:
        data = source.read()

    with open(export_file, "w") as destination:
        destination.write(data)

    print(f"Data exported successfully to {export_file}")


# Main menu
def main():
    initialize_file()

    while True:

        print("\n==============================")
        print("     EXPENSE TRACKER CLI")
        print("==============================")
        print("1. Add Transaction")
        print("2. View Transactions")
        print("3. Monthly Summary")
        print("4. Export to CSV")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_transaction()

        elif choice == "2":
            view_transactions()

        elif choice == "3":
            monthly_summary()

        elif choice == "4":
            export_csv()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1 to 5.")


if __name__ == "__main__":
    main()