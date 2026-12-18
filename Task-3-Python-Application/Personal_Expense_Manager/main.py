
"""Main application for Personal Expense Manager."""

import csv
import logging
from datetime import date
from pathlib import Path

from database import (
    add_expense,
    delete_expense,
    get_category_summary,
    get_expenses,
    get_monthly_summary,
    get_total_expenses,
)

logging.basicConfig(
    filename="expense_manager.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def show_expenses():
    expenses = get_expenses()

    if not expenses:
        print("\nNo expenses have been added yet.")
        return

    print("\nID  DATE        TITLE                     CATEGORY          AMOUNT")
    print("-" * 75)

    for item in expenses:
        print(
            f"{item['id']:<3} "
            f"{item['expense_date']:<11} "
            f"{item['title'][:24]:<25} "
            f"{item['category'][:16]:<17} "
            f"Rs. {item['amount']:.2f}"
        )


def add_new_expense():
    print("\n--- Add Expense ---")

    title = input("Expense title: ")
    amount = input("Amount (Rs.): ")
    category = input("Category: ")

    expense_date = input(
        f"Date (YYYY-MM-DD, Enter for {date.today()}): "
    ).strip() or date.today().isoformat()

    expense_id = add_expense(
        title, amount, category, expense_date
    )

    logging.info("Added expense ID %s", expense_id)

    print(f"Expense saved successfully. ID: {expense_id}")


def show_summary():
    print("\n--- Expense Summary ---")

    total = get_total_expenses()
    print(f"Total spending: Rs. {total:.2f}")

    categories = get_category_summary()

    if categories:
        print("\nCategory-wise spending:")

        for category, amount in categories:
            print(f"{category}: Rs. {amount:.2f}")
    else:
        print("No expense data available.")

    today = date.today()

    monthly_total = get_monthly_summary(
        today.year, today.month
    )

    print(
        f"\nThis month's spending: Rs. {monthly_total:.2f}"
    )


def remove_expense():
    expense_id = input(
        "Enter expense ID to delete: "
    ).strip()

    if not expense_id.isdigit():
        raise ValueError("Enter a valid numeric ID.")

    if delete_expense(int(expense_id)):
        logging.info("Deleted expense ID %s", expense_id)
        print("Expense deleted successfully.")
    else:
        print("Expense not found.")


def export_to_csv():
    expenses = get_expenses()

    if not expenses:
        print("No expenses available for export.")
        return

    output_file = Path("expense_report.csv")

    with output_file.open(
        "w", newline="", encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "id",
                "title",
                "amount",
                "category",
                "expense_date"
            ]
        )

        writer.writeheader()
        writer.writerows(expenses)

    print(f"CSV report created: {output_file.resolve()}")


def main():
    while True:

        print("""
========== PERSONAL EXPENSE MANAGER ==========

1. Add Expense
2. View All Expenses
3. View Expense Summary
4. Delete Expense
5. Export Expenses to CSV
6. Exit

==============================================
""")

        choice = input("Choose an option (1-6): ").strip()

        try:
            if choice == "1":
                add_new_expense()

            elif choice == "2":
                show_expenses()

            elif choice == "3":
                show_summary()

            elif choice == "4":
                remove_expense()

            elif choice == "5":
                export_to_csv()

            elif choice == "6":
                print("Thank you for using the application!")
                break

            else:
                print("Invalid choice. Select 1 to 6.")

        except ValueError as error:
            print(f"Input error: {error}")
            logging.warning("Input error: %s", error)

        except (OSError, RuntimeError) as error:
            print(f"Something went wrong: {error}")
            logging.exception("Application error")


if __name__ == "__main__":
    main()
