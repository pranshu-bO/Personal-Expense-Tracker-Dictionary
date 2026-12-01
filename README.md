
# 💰 Personal Expense Tracker

A Python-based command-line application designed to simplify personal expense management. The application allows users to record, organize, view, calculate, and delete expenses while maintaining persistent records through JSON-based file storage.

Built as a collaborative academic project, it demonstrates the practical implementation of fundamental Python programming concepts, data structures, file handling, and exception management.

## 🚀 Key Features

- **Add Expenses:** Record expenses with a category, amount, note, and automatically generated date.
- **View All Expenses:** Display all recorded expense entries.
- **Category-Based Filtering:** Retrieve expenses belonging to a specific category.
- **Expense Analytics:** Calculate category-wise totals and overall spending.
- **Delete Expenses:** Remove individual expense records.
- **Persistent Storage:** Automatically save and retrieve expense data using JSON.
- **Exception Handling:** Handle invalid inputs, missing records, and file-related errors.

## 🛠️ Technologies & Concepts

| Technology / Concept | Application |
|---|---|
| Python | Core programming language |
| Dictionaries | Organizing expense records |
| Lists | Managing multiple expenses |
| Functions | Modular program structure |
| Loops | Menu navigation and repeated operations |
| JSON | Data storage and retrieval |
| File Handling | Reading and writing expense records |
| Exception Handling | Managing runtime errors and invalid inputs |

## 📋 Project Information

| Detail | Information |
|---|---|
| Project Name | Personal Expense Tracker |
| Institution | K.R. Mangalam University |
| Instructor | Dr. Himanshu Srivastava |
| Project Type | Group Project |
| Team Size | 3 Members |
| Programming Language | Python |
| Interface | Command-Line Interface (CLI) |
| Data Storage | JSON |

## 👥 Team Members

| No. | Name | Roll Number | Course | Section |
|---|---|---|---|---|
| 1 | Pranshu Panwar | 2601201054 | BCA (AI and DS) (Hons) | E |
| 2 | Neerav Taneja | 2601060187 | BCA (AI and DS) | E |
| 3 | Riya Singh | 2601060251 | BCA (AI and DS) | E |

## 🤝 Work Division

All three members contributed equally to the development of the project, with each member responsible for approximately 33.33% of the overall work.

### 1. Pranshu Panwar — Development (33.33%)

- Designed the core data structure using dictionaries and lists.
- Implemented the expense creation functionality.
- Developed the expense viewing functionality.
- Implemented category-based expense filtering.
- Developed JSON-based data saving and loading functions.

### 2. Neerav Taneja — Development & Integration (33.33%)

- Developed the expense deletion functionality.
- Implemented category-wise expense calculations.
- Developed the overall expense calculation.
- Designed and implemented the main menu system.
- Integrated different program functionalities.
- Assisted with testing and debugging the complete application.

### 3. Riya Singh — Validation, Testing & Documentation (33.33%)

- Implemented input validation and exception handling.
- Handled invalid expense amounts and incorrect user inputs.
- Addressed missing categories and invalid deletion selections.
- Identified and helped resolve program errors.
- Tested different application functionalities.
- Prepared and improved project documentation.

## 📂 Project Structure

```text
Personal-Expense-Tracker/
│
├── expense_tracker.py    # Main Python application
├── expenses.json         # Expense data (generated automatically)
└── README.md             # Project documentation
```

## ⚙️ Installation & Execution

### Prerequisites

- Python 3.x
- A code editor or terminal

### Steps to Run

**1. Clone the repository**

```bash
git clone <repository-url>
```

**2. Navigate to the project directory**

```bash
cd Personal-Expense-Tracker
```

**3. Run the application**

```bash
python expense_tracker.py
```

**4. Start managing expenses**

Follow the command-line menu and select an option from 1 to 6 to perform the desired operation.

> Note: The `expenses.json` file is generated automatically when expense data is saved.

## 🧠 Data Structure Implementation

The application uses a nested dictionary structure to organize expenses by category.

### Example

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

Each category acts as a dictionary key, containing a list of expense records. Every expense is represented by a dictionary containing its amount, note, and date.

## 🛡️ Exception Handling

The application uses Python's exception-handling mechanisms to improve reliability and prevent unnecessary program termination.

| Exception | Purpose |
|---|---|
| `ValueError` | Handles invalid numerical inputs. |
| `KeyError` | Handles requests for unavailable categories. |
| `IndexError` | Handles invalid expense selection during deletion. |
| `FileNotFoundError` | Handles cases where the JSON file does not exist. |
| `JSONDecodeError` | Handles invalid or corrupted JSON data. |
| `OSError` | Handles file reading and writing errors. |
| `KeyboardInterrupt` | Handles manual program interruption using Ctrl+C. |

## 🎯 Learning Outcomes

Through this project, the team gained practical experience in:

- Implementing Python data structures.
- Writing modular programs using functions.
- Managing persistent data with JSON.
- Performing file operations.
- Handling exceptions and invalid inputs.
- Debugging and testing application functionality.
- Collaborating on a shared programming project.

## 🔮 Future Improvements

Potential enhancements for future versions include:

- Graphical User Interface (GUI).
- Monthly and yearly expense reports.
- Expense editing functionality.
- Data visualization using charts.
- Exporting expense reports to CSV or Excel.
- Budget limits and spending alerts.

## 📝 Conclusion

The Personal Expense Tracker demonstrates how fundamental Python programming concepts can be combined to develop a practical, data-driven application.

The project provided hands-on experience in application development, data organization, file management, exception handling, debugging, and collaborative programming.

---

**Developed as an academic group project at K.R. Mangalam University.**

**Team:** Pranshu Panwar | Neerav Taneja | Riya Singh
