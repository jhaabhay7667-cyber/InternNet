# Task 2 – CSV Expense Analyzer

A Python-based expense analysis utility developed as part of the **InternNet Python Development Internship**.

## Project Overview

The CSV Expense Analyzer reads expense records from a CSV file, validates the data, calculates useful expense summaries, and generates a text-based monthly expense report.

This project uses Python's built-in libraries and sample expense data.

## Features

- Read expense records from a CSV file.
- Validate dates, categories, descriptions, and amounts.
- Handle invalid or malformed records safely.
- Calculate total and average expenses.
- Generate category-wise expense summaries.
- Generate month-wise expense summaries.
- Save the generated report automatically.
- Use a separate JSON configuration file.
- Include unit tests for important functions and edge cases.

## Technologies Used

- Python
- CSV module
- JSON module
- Decimal module
- pathlib
- unittest

## Project Structure

```text
Task-2-Data-Processing/
│
├── data/
│   └── expenses.csv
│
├── output/
│   └── expense_report.txt
│
├── expense_analyzer/
│   ├── __init__.py
│   ├── analyzer.py
│   └── main.py
│
├── tests/
│   └── test_analyzer.py
│
├── config.json
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/jhaabhay7667-cyber/InternNet-Python-Development-Internship.git
```

### 2. Open the project folder

```bash
cd InternNet-Python-Development-Internship/Task-2-Data-Processing
```

### 3. Run the application

```bash
python -m expense_analyzer.main
```

### 4. Run unit tests

```bash
python -m unittest discover -s tests -v
```

### 5. View the generated report

```bash
Get-Content output/expense_report.txt -Encoding UTF8
```

## Sample Input

The application reads CSV data with these columns:

| date | category | description | amount |
|---|---|---|---:|
| 2026-12-01 | Food | Lunch | 150 |
| 2026-12-02 | Travel | Bus fare | 40 |
| 2026-12-03 | Education | Notebook | 120 |

## Sample Output

```text
MONTHLY EXPENSE REPORT

Total Transactions : 10
Total Expenses     : ₹1530.00
Average Expense    : ₹153.00

CATEGORY-WISE EXPENSES

Food                 ₹480.00
Travel               ₹200.00
Education            ₹150.00
Shopping             ₹500.00
Entertainment        ₹200.00

MONTH-WISE EXPENSES

2026-12              ₹1530.00
```

## Data Validation

The application checks:

- Required CSV columns.
- Valid date formats.
- Non-empty categories and descriptions.
- Positive numeric expense amounts.
- Invalid records are skipped and validation warnings are reported.

## Testing

The project includes unit tests for:

- Valid CSV records.
- Invalid and negative amounts.
- Invalid dates.
- Missing CSV columns.
- Expense calculations.
- Empty expense lists.
- Report generation.
- Report saving.

**Test Status:** 9 unit tests passed.

## API Usage

This version uses local CSV sample data and does not require an external API. API integration was optional for this utility.

## Internship

**Program:** InternNet Python Development Internship  
**Task:** Task 2 – File Processing and API Integration

## Made by
**Abhay Kumar Jha**