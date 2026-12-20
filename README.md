# Personal Expense Tracker

A command-line application built with Python to record, manage, and summarize daily expenses.

## Features

- Add expenses with a title, amount, category, and date.
- Automatically capitalize expense titles.
- Validate user input and prevent invalid entries.
- Choose from five predefined categories.
- View all expenses in a formatted table with a grand total.
- View spending summaries by category, sorted from highest to lowest.
- Display each category's percentage of total spending.
- Delete expenses using their ID.
- Cancel adding or deleting operations.
- Handle empty expense lists gracefully.

## Requirements

- Python 3.10 or later.
- No external libraries required.

## How to Run

1. Clone the repository or download the project.
2. Open a terminal in the project directory.
3. Run:

   ```bash
   python expense_tracker.py
   ```

## Menu Options

1. Add Expense
2. View All Expenses
3. View Summary by Category
4. Delete Expense
5. Exit

## Categories

- Food
- Transport
- Bills
- Shopping
- Other

## Future Improvements

Add JSON-based data persistence so expenses remain saved between program sessions.

## Author

Feras Alkhoury