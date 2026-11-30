import csv
import math
from datetime import date, datetime

DATA_FILE = "expenses.csv"
FIELDS = ["date", "category", "description", "amount"]
CATEGORIES = ["Food", "Travel", "Study", "Bills", "Fun"]
DATE_FORMAT = "%Y-%m-%d"
MONTH_FORMAT = "%Y-%m"
DESC_WIDTH = 28


def ensure_data_file():
    try:
        with open(DATA_FILE, newline="", encoding="utf-8") as handle:
            handle.read(1)
    except FileNotFoundError:
        with open(DATA_FILE, "w", newline="", encoding="utf-8") as handle:
            csv.DictWriter(handle, fieldnames=FIELDS).writeheader()


def parse_row(row):
    day = datetime.strptime(row["date"], DATE_FORMAT).date()
    amount = float(row["amount"])
    category = row["category"]
    if category not in CATEGORIES or amount < 0 or not math.isfinite(amount):
        raise ValueError("bad row")
    return {
        "date": day.isoformat(),
        "category": category,
        "description": row["description"],
        "amount": amount,
    }


def load_expenses():
    ensure_data_file()
    expenses = []
    skipped = 0
    with open(DATA_FILE, newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            try:
                expenses.append(parse_row(row))
            except (ValueError, KeyError, TypeError):
                skipped += 1
    if skipped:
        print(f"  Note: skipped {skipped} unreadable row(s) in {DATA_FILE}.")
    return sorted(expenses, key=lambda item: item["date"])


def append_expense(expense):
    ensure_data_file()
    record = dict(expense, amount=f"{expense['amount']:.2f}")
    with open(DATA_FILE, "a", newline="", encoding="utf-8") as handle:
        csv.DictWriter(handle, fieldnames=FIELDS).writerow(record)


def ask_date():
    today = date.today().isoformat()
    while True:
        text = input(f"Date (YYYY-MM-DD) [{today}]: ").strip() or today
        try:
            return datetime.strptime(text, DATE_FORMAT).date().isoformat()
        except ValueError:
            print("  Invalid date. Use the format YYYY-MM-DD, e.g. 2026-11-05.")


def ask_category():
    for number, name in enumerate(CATEGORIES, start=1):
        print(f"  {number}) {name}")
    while True:
        text = input("Category (number or name): ").strip()
        if text.isdigit() and 1 <= int(text) <= len(CATEGORIES):
            return CATEGORIES[int(text) - 1]
        for name in CATEGORIES:
            if text.lower() == name.lower():
                return name
        print(f"  Pick a number from 1 to {len(CATEGORIES)} or type a category name.")


def ask_description():
    while True:
        text = input("Description: ").strip()
        if text:
            return text
        print("  Description can't be empty.")


def ask_amount():
    while True:
        text = input("Amount (₹): ").strip().replace(",", "")
        try:
            value = float(text)
        except ValueError:
            print("  Amount must be a number, e.g. 120 or 99.50.")
            continue
        if not math.isfinite(value) or value <= 0:
            print("  Amount must be greater than zero.")
            continue
        return round(value, 2)


def ask_month():
    while True:
        text = input("Month (YYYY-MM): ").strip()
        try:
            return datetime.strptime(text, MONTH_FORMAT).strftime(MONTH_FORMAT)
        except ValueError:
            print("  Invalid month. Use the format YYYY-MM, e.g. 2026-11.")


def shorten(text, width):
    return text if len(text) <= width else text[: width - 3] + "..."


def print_table(expenses):
    if not expenses:
        print("  No expenses to show.")
        return
    print(f"\n{'#':>3}  {'Date':<11}{'Category':<10}{'Description':<{DESC_WIDTH}}{'Amount (₹)':>12}")
    print("-" * (3 + 2 + 11 + 10 + DESC_WIDTH + 12))
    for index, item in enumerate(expenses, start=1):
        print(
            f"{index:>3}  {item['date']:<11}{item['category']:<10}"
            f"{shorten(item['description'], DESC_WIDTH - 1):<{DESC_WIDTH}}{item['amount']:>12,.2f}"
        )
    total = sum(item["amount"] for item in expenses)
    print(f"\n{len(expenses)} expense(s), total ₹{total:,.2f}")


def add_expense():
    print("\n-- Add expense --")
    expense = {
        "date": ask_date(),
        "category": ask_category(),
        "description": ask_description(),
        "amount": ask_amount(),
    }
    append_expense(expense)
    print(f"  Saved: ₹{expense['amount']:,.2f} on {expense['category']} ({expense['date']}).")


def view_all():
    print_table(load_expenses())


def filter_expenses():
    print("\n-- Filter --")
    print("  1) By category")
    print("  2) By month")
    print("  3) By category and month")
    while True:
        choice = input("Filter type: ").strip()
        if choice in ("1", "2", "3"):
            break
        print("  Pick 1, 2 or 3.")
    category = ask_category() if choice in ("1", "3") else None
    month = ask_month() if choice in ("2", "3") else None
    matches = [
        item
        for item in load_expenses()
        if (category is None or item["category"] == category)
        and (month is None or item["date"].startswith(month))
    ]
    print_table(matches)


def show_summary():
    expenses = load_expenses()
    if not expenses:
        print("  No expenses recorded yet.")
        return
    grand_total = sum(item["amount"] for item in expenses)
    per_category = {name: 0.0 for name in CATEGORIES}
    per_month = {}
    for item in expenses:
        per_category[item["category"]] += item["amount"]
        month = item["date"][:7]
        per_month[month] = per_month.get(month, 0.0) + item["amount"]
    print("\n-- Spending by category --")
    print(f"{'Category':<12}{'Total (₹)':>14}{'Share':>9}")
    for name, amount in sorted(per_category.items(), key=lambda pair: pair[1], reverse=True):
        print(f"{name:<12}{amount:>14,.2f}{amount / grand_total:>9.1%}")
    print("\n-- Spending by month --")
    for month in sorted(per_month):
        print(f"{month:<12}{per_month[month]:>14,.2f}")
    biggest = max(expenses, key=lambda item: item["amount"])
    print(f"\nGrand total     : ₹{grand_total:,.2f}")
    print(f"Average expense : ₹{grand_total / len(expenses):,.2f}")
    print(
        f"Biggest expense : ₹{biggest['amount']:,.2f} "
        f"({biggest['description']}, {biggest['category']}, {biggest['date']})"
    )


MENU = {
    "1": ("Add expense", add_expense),
    "2": ("View all expenses", view_all),
    "3": ("Filter expenses", filter_expenses),
    "4": ("Summary", show_summary),
}


def main():
    ensure_data_file()
    while True:
        print("\n===== Expense Tracker =====")
        for key, (label, _action) in MENU.items():
            print(f"  {key}) {label}")
        print("  5) Quit")
        choice = input("Your choice: ").strip()
        if choice in MENU:
            MENU[choice][1]()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("  Please pick a number from 1 to 5.")


if __name__ == "__main__":
    main()
