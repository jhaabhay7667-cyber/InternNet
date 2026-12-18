import sqlite3
from datetime import datetime
from pathlib import Path

DEFAULT_DB = Path(__file__).with_name("expenses.db")


def connect(db_path=DEFAULT_DB):
    """Connect to SQLite database and create table."""

    connection = sqlite3.connect(db_path)
    connection.row_factory = sqlite3.Row

    connection.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL CHECK(amount > 0),
            category TEXT NOT NULL,
            expense_date TEXT NOT NULL
        )
    """)

    connection.commit()
    return connection


def validate_expense(title, amount, category, expense_date):
    """Validate expense information."""

    title = title.strip()
    category = category.strip()

    if not title:
        raise ValueError("Title cannot be empty.")

    if not category:
        raise ValueError("Category cannot be empty.")

    try:
        amount = float(amount)
    except (TypeError, ValueError):
        raise ValueError("Amount must be a number.") from None

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    try:
        parsed_date = datetime.strptime(
            expense_date, "%Y-%m-%d"
        )
    except (TypeError, ValueError):
        raise ValueError("Date must be YYYY-MM-DD.") from None

    return (
        title,
        amount,
        category,
        parsed_date.strftime("%Y-%m-%d")
    )


def add_expense(title, amount, category, expense_date,
                db_path=DEFAULT_DB):

    title, amount, category, expense_date = validate_expense(
        title, amount, category, expense_date
    )

    with connect(db_path) as connection:
        cursor = connection.execute("""
            INSERT INTO expenses
            (title, amount, category, expense_date)
            VALUES (?, ?, ?, ?)
        """, (title, amount, category, expense_date))

        return cursor.lastrowid


def get_expenses(db_path=DEFAULT_DB):
    """Get all expense records."""

    with connect(db_path) as connection:
        rows = connection.execute("""
            SELECT * FROM expenses
            ORDER BY expense_date DESC, id DESC
        """).fetchall()

        return [dict(row) for row in rows]


def delete_expense(expense_id, db_path=DEFAULT_DB):
    """Delete expense by ID."""

    with connect(db_path) as connection:
        cursor = connection.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

        return cursor.rowcount > 0


def get_total_expenses(db_path=DEFAULT_DB):
    """Calculate total expenses."""

    with connect(db_path) as connection:
        row = connection.execute("""
            SELECT COALESCE(SUM(amount), 0) AS total
            FROM expenses
        """).fetchone()

        return float(row["total"])


def get_category_summary(db_path=DEFAULT_DB):
    """Calculate category-wise expenses."""

    with connect(db_path) as connection:
        rows = connection.execute("""
            SELECT category, SUM(amount) AS total
            FROM expenses
            GROUP BY category
            ORDER BY total DESC
        """).fetchall()

        return [
            (row["category"], float(row["total"]))
            for row in rows
        ]


def get_monthly_summary(year, month, db_path=DEFAULT_DB):
    """Calculate expenses for a particular month."""

    if not 1 <= int(month) <= 12:
        raise ValueError("Month must be between 1 and 12.")

    month_key = f"{int(year):04d}-{int(month):02d}"

    with connect(db_path) as connection:
        row = connection.execute("""
            SELECT COALESCE(SUM(amount), 0) AS total
            FROM expenses
            WHERE substr(expense_date, 1, 7) = ?
        """, (month_key,)).fetchone()

        return float(row["total"])
