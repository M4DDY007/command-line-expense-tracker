import csv
import os
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.csv")
DATE_FORMAT = "%Y-%m-%d"
MONTH_FORMAT = "%Y-%m"
FIELDS = ["date", "category", "amount", "note"]


def load_expenses():
    """Load expenses from the CSV file. Returns a list of expense dictionaries."""
    expenses = []
    if not os.path.exists(DATA_FILE):
        return expenses

    with open(DATA_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            # Skip completely blank rows
            if not any(value.strip() for value in row.values() if value is not None):
                continue
            expenses.append(
                {
                    "date": (row.get("date") or "").strip(),
                    "category": (row.get("category") or "").strip(),
                    "amount": (row.get("amount") or "").strip(),
                    "note": (row.get("note") or "").strip(),
                }
            )
    return expenses


def save_expense(expense):
    """Append a single expense to the CSV file, creating it with a header if needed."""
    file_exists = os.path.exists(DATA_FILE)
    needs_header = (not file_exists) or os.path.getsize(DATA_FILE) == 0

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow(expense)


def parse_date(date_text):
    """Parse a date string in YYYY-MM-DD format. Returns a datetime or None."""
    try:
        return datetime.strptime(date_text, DATE_FORMAT)
    except ValueError:
        return None


def parse_amount(amount_text):
    """Parse and validate an expense amount.

    Returns (amount_float, error_message).
    Rejects empty, non-numeric, zero, and negative amounts with a clear message.
    """
    if amount_text is None or amount_text.strip() == "":
        return None, "Amount cannot be empty. Please enter a positive number (example: 12.50)."

    cleaned = amount_text.strip().replace(",", "")
    # Allow a leading currency symbol for convenience
    if cleaned.startswith("$"):
        cleaned = cleaned[1:].strip()

    try:
        amount = float(cleaned)
    except ValueError:
        return None, f"Amount '{amount_text.strip()}' is not a valid number. Please enter a positive number (example: 12.50)."

    if amount < 0:
        return None, f"Amount cannot be negative ({amount_text.strip()}). Please enter a positive number."
    if amount == 0:
        return None, "Amount must be greater than zero. Please enter a positive number."

    return round(amount, 2), None


def prompt_non_empty(prompt_text, field_name):
    """Prompt for a required text value."""
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print(f"{field_name} cannot be empty. Please try again.")


def add_expense():
    """Prompt the user for expense details, validate them, and save the expense."""
    print("\n=== Add Expense ===")
    print("Enter the expense details. Date format: YYYY-MM-DD (example: 2026-04-15)")

    # Date
    while True:
        date_text = input("Date (YYYY-MM-DD): ").strip()
        if not date_text:
            print("Date cannot be empty. Please enter a date in YYYY-MM-DD format.")
            continue
        parsed_date = parse_date(date_text)
        if parsed_date is None:
            print(f"Invalid date '{date_text}'. Please use YYYY-MM-DD format (example: 2026-04-15).")
            continue
        date_value = parsed_date.strftime(DATE_FORMAT)
        break

    # Category
    category = prompt_non_empty("Category (e.g., Food, Transport): ", "Category")

    # Amount (must not be empty or negative)
    while True:
        amount_text = input("Amount: ")
        amount_value, error = parse_amount(amount_text)
        if error:
            print(error)
            continue
        break

    # Note
    note = input("Note (optional): ").strip()

    expense = {
        "date": date_value,
        "category": category,
        "amount": f"{amount_value:.2f}",
        "note": note,
    }
    save_expense(expense)

    print("\nExpense saved:")
    print(f"  Date:     {expense['date']}")
    print(f"  Category: {expense['category']}")
    print(f"  Amount:   ${amount_value:.2f}")
    print(f"  Note:     {expense['note'] or '(none)'}")


def get_month_expenses(expenses, month_text):
    """Return expenses that belong to the given month (YYYY-MM)."""
    month_text = month_text.strip()
    try:
        datetime.strptime(month_text, MONTH_FORMAT)
    except ValueError:
        return None, f"Invalid month '{month_text}'. Please use YYYY-MM format (example: 2026-04)."

    matched = []
    for expense in expenses:
        parsed = parse_date(expense.get("date", ""))
        if parsed is None:
            continue
        if parsed.strftime(MONTH_FORMAT) == month_text:
            amount, error = parse_amount(expense.get("amount", ""))
            if error:
                # Skip malformed records but don't crash the summary
                continue
            matched.append({**expense, "amount_value": amount, "date_parsed": parsed})
    return matched, None


def print_monthly_summary():
    """Print total spent, total per category, and largest expense for a chosen month."""
    print("\n=== Monthly Summary ===")
    month_text = input("Enter month (YYYY-MM, example: 2026-04): ").strip()
    if not month_text:
        print("Month cannot be empty. Please enter a month in YYYY-MM format.")
        return

    expenses = load_expenses()
    matched, error = get_month_expenses(expenses, month_text)
    if error:
        print(error)
        return

    print(f"\nSummary for {month_text}")
    print("-" * 40)

    if not matched:
        print("No expenses found for this month.")
        print("Total spent: $0.00")
        return

    total = sum(item["amount_value"] for item in matched)
    print(f"Total spent: ${total:.2f}")
    print(f"Number of expenses: {len(matched)}")

    # Total per category
    category_totals = {}
    for item in matched:
        category = item["category"] or "Uncategorized"
        category_totals[category] = category_totals.get(category, 0.0) + item["amount_value"]

    print("\nTotal per category:")
    for category, amount in sorted(category_totals.items(), key=lambda pair: (-pair[1], pair[0].lower())):
        print(f"  - {category}: ${amount:.2f}")

    # Largest expense
    largest = max(matched, key=lambda item: item["amount_value"])
    print("\nLargest expense:")
    print(f"  Date:     {largest['date']}")
    print(f"  Category: {largest['category']}")
    print(f"  Amount:   ${largest['amount_value']:.2f}")
    print(f"  Note:     {largest.get('note') or '(none)'}")


def list_expenses():
    """Show all saved expenses."""
    print("\n=== All Expenses ===")
    expenses = load_expenses()
    if not expenses:
        print("No expenses recorded yet.")
        return

    print(f"{'Date':<12} {'Category':<15} {'Amount':>10}  Note")
    print("-" * 70)
    for expense in expenses:
        amount_text = expense.get("amount", "")
        amount, error = parse_amount(amount_text)
        amount_display = f"${amount:.2f}" if not error else amount_text
        note = expense.get("note", "")
        print(f"{expense.get('date', ''):<12} {expense.get('category', ''):<15} {amount_display:>10}  {note}")
    print("-" * 70)
    print(f"Total records: {len(expenses)}")


def show_menu():
    """Display the main menu."""
    print("\n=================================")
    print("   Command-Line Expense Tracker  ")
    print("=================================")
    print("1. Add an expense")
    print("2. View monthly summary")
    print("3. List all expenses")
    print("4. Exit")


def main():
    """Run the expense tracker menu loop."""
    print("Welcome to the Command-Line Expense Tracker!")
    print(f"Data file: {DATA_FILE}")

    while True:
        show_menu()
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            print_monthly_summary()
        elif choice == "3":
            list_expenses()
        elif choice == "4":
            print("Goodbye! Your expenses are saved.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
