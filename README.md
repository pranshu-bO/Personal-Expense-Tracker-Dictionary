# Personal Expense Tracker

A simple command-line expense tracker written in Python. It allows users to add, view, calculate totals, and delete expenses. All expense data is automatically saved in a JSON file, so it remains available the next time the program runs.

**Main Concepts Used:** Dictionary, List, File Handling, JSON, Exception Handling, Functions, and Loops.

---

## Project Details

| | |
|---|---|
| **College** | KR Mangalam University |
| **Instructor** | Dr. Himanshu Srivastava |
| **Project Type** | Group Project (3 Members) |
| **Programming Language** | Python |

## Group Members

| No. | Name | Roll No. | Course | Section |
|---|---|---|---|---|
| 1 | Pranshu Panwar | 2601201054 | BCA (AI and DS) (Hons) | E |
| 2 | Neerav Taneja | 2601060187 | BCA (AI and DS) | E |
| 3 | Riya Singh | 2601060251 | BCA (AI and DS) | E |

---

## Work Division

All three group members contributed equally to the development of this project, with each member responsible for approximately **33.33% of the total work**.

### 1. Pranshu Panwar (33.33%)

- Designed the main data structure using dictionaries and lists.
- Developed the add expense feature.
- Implemented the view all expenses feature.
- Implemented the view expenses by category feature.
- Developed the save and load functions using JSON file handling.

### 2. Neerav Taneja (33.33%)

- Developed the delete expense feature.
- Implemented the total per category calculation.
- Implemented the overall expense calculation.
- Designed and developed the main menu.
- Worked on integrating different features and testing the complete program.

### 3. Riya Singh (33.33%)

- Worked on input validation and exception handling.
- Helped handle invalid expense amounts and incorrect user inputs.
- Worked on handling missing categories and invalid deletion numbers.
- Helped identify and fix errors during program execution.
- Tested different program features to ensure they worked correctly.
- Prepared and improved the project documentation, including this README file.

---

## Features

1. **Add an Expense:** Add an expense by entering its category, amount, and note. The date is added automatically.
2. **View All Expenses:** Display all recorded expenses.
3. **View by Category:** View expenses belonging to a particular category.
4. **Calculate Totals:** Display the total expense for each category and the overall total.
5. **Delete an Expense:** Remove an expense from the records.
6. **Automatic Data Saving:** All expenses are saved in `expenses.json`.
7. **Error Handling:** Handles invalid inputs and file-related errors without unnecessarily crashing the program.

---

## How the Concepts Are Used

### 1. Dictionary

A dictionary is used to store expenses according to their categories. The category name acts as the key, while its value contains a list of expenses.

### 2. List

Each category contains a list of expenses. Every individual expense is stored as a dictionary containing its amount, note, and date.

### 3. Exception Handling

`try` and `except` blocks are used to handle errors such as invalid amounts, missing categories, incorrect deletion numbers, and file-related problems.

### 4. File Handling and JSON

The program uses JSON to save expense information in a file. This allows users to access their previous expenses even after closing and reopening the program.

### 5. Functions and Loops

Functions divide the program into smaller, manageable parts, while loops keep the main menu running until the user chooses to exit.

---

## Example of the Data Structure

```python
expenses = {
    "food": [
        {
            "amount": 120.0,
            "note": "lunch",
            "date": "2026-11-27"
        }
    ],
    "travel": [
        {
            "amount": 50.0,
            "note": "bus",
            "date": "2026-11-27"
        }
    ]
}
```

---

## Exceptions Handled

| Exception | Where It Is Used |
|---|---|
| `ValueError` | When the user enters letters or an invalid number instead of an expense amount. |
| `KeyError` | When a requested category does not exist. |
| `IndexError` | When the user enters an invalid expense number while deleting. |
| `FileNotFoundError` | When the JSON data file has not been created yet. |
| `JSONDecodeError` | When the JSON file contains invalid or corrupted data. |
| `OSError` | When a file cannot be opened or saved. |
| `KeyboardInterrupt` | When the user presses Ctrl+C to interrupt the program. |

---

## How to Run

**Requirements:**
- Python 3 installed on your computer.
- A code editor or terminal.

**Steps:**

1. Save the Python program as `expense_tracker.py`.
2. Open a terminal in the folder containing the program.
3. Run the following command:

```bash
python expense_tracker.py
```

4. Select an option from the main menu (1 to 6).
5. Follow the instructions displayed on the screen.

---

## Project Files

| File | Description |
|---|---|
| `expense_tracker.py` | Contains the complete Python program. |
| `expenses.json` | Stores expense records and is created automatically when needed. |
| `README.md` | Contains the project description, features, work division, and instructions. |

---

## Conclusion

The Personal Expense Tracker is a simple Python-based application that helps users manage their daily expenses through a command-line interface. It demonstrates the practical use of dictionaries, lists, functions, exception handling, and JSON file handling.

Working on this project helped all three group members understand how different Python concepts can be combined to develop a useful application. It also provided experience in teamwork, problem-solving, debugging, and program testing.
