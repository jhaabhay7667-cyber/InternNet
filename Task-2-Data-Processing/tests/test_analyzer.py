
import unittest
import tempfile
from pathlib import Path
from datetime import date
from decimal import Decimal

from expense_analyzer.analyzer import (
    read_expenses,
    calculate_summary,
    generate_report,
    save_report
)


class TestExpenseAnalyzer(unittest.TestCase):

    def test_read_valid_expenses(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "expenses.csv"

            csv_path.write_text(
                "date,category,description,amount\n"
                "2026-12-01,Food,Lunch,150\n"
                "2026-12-02,Travel,Bus fare,40\n",
                encoding="utf-8"
            )

            expenses, errors = read_expenses(csv_path)

            self.assertEqual(len(expenses), 2)
            self.assertEqual(len(errors), 0)
            self.assertEqual(expenses[0]["amount"], Decimal("150"))

    def test_invalid_amount(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "expenses.csv"

            csv_path.write_text(
                "date,category,description,amount\n"
                "2026-12-01,Food,Lunch,abc\n",
                encoding="utf-8"
            )

            expenses, errors = read_expenses(csv_path)

            self.assertEqual(len(expenses), 0)
            self.assertEqual(len(errors), 1)

    def test_negative_amount(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "expenses.csv"

            csv_path.write_text(
                "date,category,description,amount\n"
                "2026-12-01,Food,Lunch,-100\n",
                encoding="utf-8"
            )

            expenses, errors = read_expenses(csv_path)

            self.assertEqual(len(expenses), 0)
            self.assertEqual(len(errors), 1)

    def test_invalid_date(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "expenses.csv"

            csv_path.write_text(
                "date,category,description,amount\n"
                "invalid-date,Food,Lunch,150\n",
                encoding="utf-8"
            )

            expenses, errors = read_expenses(csv_path)

            self.assertEqual(len(expenses), 0)
            self.assertEqual(len(errors), 1)

    def test_missing_columns(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            csv_path = Path(temp_dir) / "expenses.csv"

            csv_path.write_text(
                "date,category,amount\n"
                "2026-12-01,Food,150\n",
                encoding="utf-8"
            )

            with self.assertRaises(ValueError):
                read_expenses(csv_path)

    def test_calculate_summary(self):
        expenses = [
            {
                "date": date(2026, 12, 1),
                "category": "Food",
                "description": "Lunch",
                "amount": Decimal("150")
            },
            {
                "date": date(2026, 12, 2),
                "category": "Travel",
                "description": "Bus fare",
                "amount": Decimal("50")
            }
        ]

        summary = calculate_summary(expenses)

        self.assertEqual(summary["total"], Decimal("200"))
        self.assertEqual(summary["average"], Decimal("100"))
        self.assertEqual(summary["count"], 2)
        self.assertEqual(
            summary["category_totals"]["Food"],
            Decimal("150")
        )

    def test_empty_expenses(self):
        with self.assertRaises(ValueError):
            calculate_summary([])

    def test_generate_report(self):
        summary = {
            "total": Decimal("500"),
            "average": Decimal("250"),
            "count": 2,
            "category_totals": {
                "Food": Decimal("300"),
                "Travel": Decimal("200")
            },
            "monthly_totals": {
                "2026-12": Decimal("500")
            }
        }

        report = generate_report(summary, "INR")

        self.assertIn("MONTHLY EXPENSE REPORT", report)
        self.assertIn("Food", report)
        self.assertIn("Travel", report)
        self.assertIn("500.00", report)

    def test_save_report(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output_path = Path(temp_dir) / "output" / "report.txt"

            report = "Expense Report\nTotal: INR 500"

            save_report(report, output_path)

            self.assertTrue(output_path.exists())
            self.assertEqual(
                output_path.read_text(encoding="utf-8"),
                report
            )


if __name__ == "__main__":
    unittest.main()
