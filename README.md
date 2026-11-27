# Personal Expense Tracker

A simple command-line expense tracker written in Python. It lets you add, view, total and delete expenses, and saves everything to a file so the data is still there the next time you run it.

**Main concepts used:** Dictionary, List, Exception Handling

---

## Project Details

| | |
|---|---|
| **College** | KR Mangalam University |
| **Instructor** | Dr Himanshu Srivastava |
| **Project Type** | Group Project (2 members) |

## Group Members

| No. | Name | Roll No. | Course | Section |
|---|---|---|---|---|
| 1 | Pranshu Panwar | 2601201054 | BCA (AI and DS) (Hons) | E |
| 2 | Neerav Taneja | 2601060187 | BCA (AI and DS) | E |

---

## Work Division

Both members contributed equally. Each of us did **half of the work**.

**Pranshu Panwar (50%)**
- Designed the data structure (dictionary of categories, each holding a list of expenses)
- Wrote the add expense feature
- Wrote the view all and view by category features
- Wrote the save and load functions using a JSON file

**Neerav Taneja (50%)**
- Wrote the exception handling (invalid amounts, missing categories, wrong delete numbers, broken file)
- Wrote the delete expense feature
- Wrote the total per category feature
- Built the main menu and tested the whole program
- Wrote this README

---

## Features

1. Add an expense (category, amount, note, date is added automatically)
2. View all expenses
3. View expenses of one category
4. Show total per category and the overall total
5. Delete an expense
6. Data is saved automatically in `expenses.json`

## How the Concepts Are Used

- **Dictionary:** stores the expenses. The key is the category name and the value is a list of expenses.
- **List:** each category keeps its expenses in a list. Each expense is a small dictionary with amount, note and date.
- **Exception Handling:** `try/except` is used to handle wrong input and file problems without the program crashing.

Example of the data structure:

```python
expenses = {
    "food": [{"amount": 120.0, "note": "lunch", "date": "2026-11-27"}],
    "travel": [{"amount": 50.0, "note": "bus", "date": "2026-11-27"}]
}
```

## Exceptions Handled

| Exception | Where it is used |
|---|---|
| `ValueError` | User types letters instead of a number |
| `KeyError` | Category does not exist |
| `IndexError` | Delete number does not exist |
| `FileNotFoundError` | Data file is not created yet (first run) |
| `JSONDecodeError` | Data file is broken |
| `OSError` | File cannot be saved |
| `KeyboardInterrupt` | User presses Ctrl+C |

## How to Run

1. Make sure Python 3 is installed
2. Put `expense_tracker.py` in a folder
3. Open a terminal in that folder and run:

```
python expense_tracker.py
```

4. Choose an option from the menu (1 to 6)

## Files

- `expense_tracker.py` - the full program (single file)
- `expenses.json` - created automatically when you add the first expense
- `README.md` - this file
