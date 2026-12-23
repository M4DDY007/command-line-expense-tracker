# Command-Line Expense Tracker

A simple terminal program that records daily expenses, saves them to a CSV file, and prints a monthly summary.

## Features

- Add an expense with **date**, **category**, **amount**, and **note**
- Validates input:
  - rejects empty dates/categories
  - rejects invalid date formats
  - rejects empty, non-numeric, zero, or negative amounts with a clear message
- Saves every expense to `expenses.csv` so data persists after the program restarts
- Prints a monthly summary for a chosen month:
  - total spent
  - total per category
  - largest expense
- Lists all saved expenses

## Project Files

- `expense_tracker.py` — main program
- `expenses.csv` — sample expense data file
- `README.md` — usage instructions and examples

## Requirements

- Python 3.8+ (no external packages required)

## How to Run

1. Open a terminal in this project folder.
2. Run:

```bash
python expense_tracker.py
```

On Windows, you may also use:

```powershell
py expense_tracker.py
```

## Menu Options

When the program starts, you'll see:

```text
=================================
   Command-Line Expense Tracker
=================================
1. Add an expense
2. View monthly summary
3. List all expenses
4. Exit
```

## Example Commands & Output

### 1) Add an expense

```text
Choose an option (1-4): 1

=== Add Expense ===
Enter the expense details. Date format: YYYY-MM-DD (example: 2026-04-15)
Date (YYYY-MM-DD): 2026-04-20
Category (e.g., Food, Transport): Food
Amount: 14.25
Note: Lunch

Expense saved:
  Date:     2026-04-20
  Category: Food
  Amount:   $14.25
  Note:     Lunch
```

### 2) Amount validation (clear error messages)

```text
Choose an option (1-4): 1

=== Add Expense ===
Enter the expense details. Date format: YYYY-MM-DD (example: 2026-04-15)
Date (YYYY-MM-DD): 2026-04-21
Category (e.g., Food, Transport): Snacks
Amount: -5
Amount cannot be negative (-5). Please enter a positive number.
Amount:
Amount cannot be empty. Please enter a positive number (example: 12.50).
Amount: abc
Amount 'abc' is not a valid number. Please enter a positive number (example: 12.50).
Amount: 5
Note: Chips
```

### 3) View a monthly summary

Using the included sample `expenses.csv`:

```text
Choose an option (1-4): 2

=== Monthly Summary ===
Enter month (YYYY-MM, example: 2026-04): 2026-04

Summary for 2026-04
----------------------------------------
Total spent: $107.44
Number of expenses: 6

Total per category:
  - Utilities: $45.00
  - Entertainment: $22.99
  - Food: $20.70
  - Transport: $18.75

Largest expense:
  Date:     2026-04-10
  Category: Utilities
  Amount:   $45.00
  Note:     Electricity bill
```

### 4) List all expenses

```text
Choose an option (1-4): 3

=== All Expenses ===
Date         Category           Amount  Note
----------------------------------------------------------------------
2026-04-01   Food               $12.50  Lunch at cafe
2026-04-02   Transport           $3.75  Bus fare
2026-04-03   Food                $8.20  Coffee and snack
2026-04-10   Utilities          $45.00  Electricity bill
2026-04-15   Transport          $15.00  Taxi
2026-04-18   Entertainment      $22.99  Movie ticket
2026-03-05   Food               $10.00  Lunch
2026-03-20   Transport           $7.50  Train ticket
----------------------------------------------------------------------
Total records: 8
```

## Data Format

Expenses are stored in `expenses.csv` with these columns:

```csv
date,category,amount,note
2026-04-01,Food,12.50,Lunch at cafe
```

- `date` is stored as `YYYY-MM-DD`
- `amount` is stored as a positive number with 2 decimal places

## Notes

- The program creates `expenses.csv` automatically if it does not exist.
- Data is appended to the CSV file, so existing records are kept after restarting the program.
