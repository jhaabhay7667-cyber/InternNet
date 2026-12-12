
import csv
from pathlib import Path
from datetime import date
from decimal import Decimal, InvalidOperation


def read_expenses(file_path):
    """Read and validate expense records from a CSV file."""

    expenses = []
    errors = []

    required_columns = {"date", "category", "description", "amount"}

    with open(file_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
            raise ValueError("CSV file is missing required columns.")

        for row_number, row in enumerate(reader, start=2):
            try:
                expense_date = date.fromisoformat(row["date"].strip())
                category = row["category"].strip()
                description = row["description"].strip()
                amount = Decimal(row["amount"].strip())

                if not category or not description:
                    raise ValueError("Category and description cannot be empty.")

                if not amount.is_finite() or amount <= 0:
                    raise ValueError("Amount must be a positive number.")

                expenses.append({
                    "date": expense_date,
                    "category": category,
                    "description": description,
                    "amount": amount
                })

            except (ValueError, InvalidOperation, AttributeError):
                errors.append(f"Invalid data in row {row_number}.")

    return expenses, errors


from collections import defaultdict


def calculate_summary(expenses):
    """Calculate total, average, category and monthly expenses."""

    if not expenses:
        raise ValueError("No valid expense records found.")

    total = sum(
        (expense["amount"] for expense in expenses),
        Decimal("0")
    )

    category_totals = defaultdict(lambda: Decimal("0"))
    monthly_totals = defaultdict(lambda: Decimal("0"))

    for expense in expenses:
        category = expense["category"]
        month = expense["date"].strftime("%Y-%m")
        amount = expense["amount"]

        category_totals[category] += amount
        monthly_totals[month] += amount

    average = total / len(expenses)

    return {
        "total": total,
        "average": average,
        "count": len(expenses),
        "category_totals": dict(category_totals),
        "monthly_totals": dict(monthly_totals)
    }

def generate_report(summary, currency="INR"):
    """Generate a readable expense report."""

    symbol = "₹" if currency == "INR" else currency

    report = [
        "=" * 45,
        "          MONTHLY EXPENSE REPORT",
        "=" * 45,
        f"Total Transactions : {summary['count']}",
        f"Total Expenses    : {symbol}{summary['total']:.2f}",
        f"Average Expense   : {symbol}{summary['average']:.2f}",
        "",
        "CATEGORY-WISE EXPENSES",
        "-" * 45
    ]

    for category, amount in summary["category_totals"].items():
        report.append(f"{category:<20} {symbol}{amount:.2f}")

    report.extend([
        "",
        "MONTH-WISE EXPENSES",
        "-" * 45
    ])

    for month, amount in summary["monthly_totals"].items():
        report.append(f"{month:<20} {symbol}{amount:.2f}")

    report.append("=" * 45)

    return "\n".join(report)

def save_report(report, output_path):
    """Save the generated report to a text file."""

    output_path = Path(output_path)

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(report)

    print(f"\nReport saved successfully: {output_path}")
