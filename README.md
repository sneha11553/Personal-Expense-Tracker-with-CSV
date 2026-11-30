# Personal Expense Tracker (CSV)

A command-line program to record daily expenses, save them to a CSV file, and see totals by category and month.

## Requirements

- Python 3.10 or newer
- No extra packages (uses only `csv`, `datetime` and `math`)

## How to run

```
python3 expense_tracker.py
```

Run it from the folder that contains `expense_tracker.py`. The program creates `expenses.csv` automatically if it is missing, and all data is still there the next time you start it.

## Menu

| Option | What it does |
| --- | --- |
| 1 | Add an expense (date, category, description, amount) |
| 2 | View all expenses in a table |
| 3 | Filter by category, by month, or both |
| 4 | Summary: totals per category, totals per month, grand total, average and biggest expense |
| 5 | Quit |

## Categories

Food, Travel, Study, Bills, Fun

## Input rules

- Date must be a real date in `YYYY-MM-DD` format (press Enter to use today)
- Amount must be a number greater than zero
- Description cannot be empty
- Rows in the CSV that are damaged are skipped with a warning instead of crashing the program

## Example `expenses.csv`

```
date,category,description,amount
2026-10-03,Food,Lunch at canteen,85.00
2026-10-05,Travel,Local train pass,450.00
2026-10-08,Study,Python reference book,620.50
2026-10-15,Fun,"Movie tickets, with friends",500.00
2026-11-14,Bills,Internet bill,699.00
```

All sample data is made up.
