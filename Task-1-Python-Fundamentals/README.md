# Python Fundamentals and Problem Solving
### InternNet – Python Development Internship | Task 1

## About This Project

This repository contains three beginner-friendly Python applications developed as part of **Task 1: Python Fundamentals and Problem Solving** for the InternNet Python Development Internship.

The main objective of this task is to demonstrate my understanding of Python fundamentals, problem-solving techniques, functions, data structures, exception handling, and basic software testing.

## Projects Included

### 1. Student Grade Calculator

A Python application that calculates a student's academic result based on marks obtained in five subjects.

**Features:**
- Accepts student name and subject-wise marks.
- Validates marks between 0 and 100.
- Calculates total marks and average.
- Assigns grades based on the average.
- Displays Pass or Fail status.
- Handles invalid numeric input.

**File:** `grade_calculator.py`

**Run:**
```bash
python grade_calculator.py
```

**Sample Output:**
```text
==== Student Grade Calculator ====
Enter student name: Abhay

==== Result ====
Name: Abhay
Total Marks: 420.0 / 500
Average: 84.00
Grade: A
Result: Pass - Good job
```

### 2. Contact Book

A menu-driven Python application for managing contact information.

**Features:**
- Add new contacts.
- View all saved contacts.
- Search contacts by name.
- Update existing contact details.
- Delete contacts.
- Validate phone numbers.
- Prevent duplicate contacts.
- Handle invalid menu choices.

**File:** `contact_book.py`

**Run:**
```bash
python contact_book.py
```

**Sample Output:**
```text
====== CONTACT BOOK ======
1. Add Contact
2. View Contacts
3. Search Contact
4. Update Contact
5. Delete Contact
6. Exit

Enter your choice (1-6): 1
Enter name: Abhay
Enter phone number: 9708829220

Contact added successfully!
```

**Note:** Contacts are stored in memory and are not permanently saved after the application closes.

### 3. Number Analysis Tool

A menu-driven Python application that performs different mathematical operations and analyzes numbers.

**Features:**
- Check whether a number is even or odd.
- Check whether a number is prime.
- Calculate factorial of a number.
- Find maximum and minimum values.
- Calculate the average of multiple numbers.
- Find unique numbers using a set.
- Handle invalid input and negative factorial values.

**File:** `number_analysis.py`

**Run:**
```bash
python number_analysis.py
```

**Sample Output:**
```text
====== ANALYSIS RESULT ======
Maximum Number: 30
Minimum Number: 10
Average: 20.00
Unique Numbers: [10, 20, 30]
```

## Technologies Used

- Python 3.10+
- Visual Studio Code
- Git
- GitHub
- Python Unittest Framework

## Python Concepts Demonstrated

This task demonstrates the following Python concepts:

- Variables and data types
- Operators and expressions
- Conditional statements
- Loops
- Functions and return values
- Lists and tuples
- Dictionaries and sets
- Input and output operations
- Exception handling using `try-except`
- Basic type hints
- Modular code organization
- Unit testing

## Project Structure

```text
task1-py-fundamentals/
│
├── grade_calculator.py
├── contact_book.py
├── number_analysis.py
│
├── test_contact_book.py
├── test_number_analysis.py
│
├── README.md
└── .gitignore
```

## Installation and Setup

### Step 1: Install Python

Install Python 3.10 or later.

Check your Python version:

```bash
python --version
```

### Step 2: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 3: Open the Project Folder

```bash
cd task1-py-fundamentals
```

### Step 4: Run the Applications

Run each project separately:

```bash
python grade_calculator.py
```

```bash
python contact_book.py
```

```bash
python number_analysis.py
```

## Testing

Unit tests have been created for the Contact Book and Number Analysis Tool.

Run Contact Book tests:

```bash
python -m unittest test_contact_book -v
```

Run Number Analysis Tool tests:

```bash
python -m unittest test_number_analysis -v
```

Run all tests together:

```bash
python -m unittest discover -v
```

### Test Results

**Final test execution: 16 tests passed successfully.**

| Test File | Tests Passed |
|---|---:|
| `test_contact_book.py` | 6 |
| `test_number_analysis.py` | 10 |
| **Total** | **16** |

```text
Ran 16 tests in 0.002s

OK
```

## Learning Outcomes

Through this task, I gained practical experience in:

- Writing Python programs from scratch.
- Breaking problems into reusable functions.
- Working with Python's built-in data structures.
- Validating user input.
- Handling runtime errors.
- Organizing code into separate files.
- Writing and executing unit tests.
- Using Git and GitHub for version control.

## Made by
**Abhay Kumar Jha**

## Internship
**Organization:** InternNet  
**Domain:** Python Development  
**Task:** Task 1 – Python Fundamentals and Problem Solving
