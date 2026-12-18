# Requirements and Design - Personal Expense Manager

## Purpose
This application helps users record and manage daily expenses.

## Main Features
1. Add new expenses.
2. View all expenses.
3. Delete expenses.
4. Calculate total spending.
5. Show category-wise spending.
6. Show monthly spending.
7. Export expense records to CSV.

## Technology Used
- Python
- SQLite
- CSV
- Pytest

## Database Design
Table: expenses
| Field | Data Type |
|---|---|
| id | INTEGER PRIMARY KEY |
| title | TEXT |
| amount | REAL |
| category | TEXT |
| expense_date | TEXT |

## Project Structure
- main.py: Application menu and user interaction.
- databse.py: Database operations.
-tests/: Automated test cases.

## Storage
SQLite is used to store expense records permanently.

## Limitations
This version is an offline, single-user command-line application. It does not include cloud synchronization or user accounts.