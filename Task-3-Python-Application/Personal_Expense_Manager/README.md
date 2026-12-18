# Personal Expense Manager
A python-based application to manage daily personal expenses.

## Features
- Add expenses
- View expense records
- Delete expenses
- Calculate total spending
- Category-wise summary
-Monthly summary
- Export reports to CSV 
-SQLite database storage
- Input validation
- Automated testing

## Requirements
- Python 3.10+
- Pytest

## Installation
```bash
py -m venv .venv
.venv\Scripts\activate
py -m pip install -r requirements.txt
```

## Run Application
```bash
py main.py
```

## Run Tests
```bash
py -m pytest -v
```

## Database
The application automatically creates an SQLite database named expenses.db.

## CSV Export
Choose option 5 from the application menu to generate expense_report.csv.

## Learning Outcomes
- Pyhton functions and modules
- SQLite databse operations
- File handling
- Exception handling
- CSV processing
- Automated testing
