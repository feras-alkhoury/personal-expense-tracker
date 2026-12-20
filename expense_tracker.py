
import math
from datetime import date

CATEGORIES = [
    "Food",
    "Transport",
    "Bills",
    "Shopping",
    "Other"
]

# Sample data for demonstration purposes.
expenses = [
    {"title": "Groceries", "amount": 45.50, "category": "Food", "date": "2026-12-15"},
    {"title": "Bus ticket", "amount": 3.00, "category": "Transport", "date": "2026-12-15"},
    {"title": "Electricity", "amount": 25.00, "category": "Bills", "date": "2026-12-16"},
    {"title": "Restaurant", "amount": 18.75, "category": "Food", "date": "2026-12-17"},
    {"title": "New shirt", "amount": 30.00, "category": "Shopping", "date": "2026-12-18"},
    {"title": "Taxi", "amount": 8.50, "category": "Transport", "date": "2026-12-18"},
    {"title": "Coffee", "amount": 5.00, "category": "Other", "date": "2026-12-19"}
]


def get_valid_title():
    while True:
        title = input(
            "Enter expense title (or 'cancel' to go back): "
        ).strip()

        if title.lower() == "cancel":
            return None

        if title:
            return title.title()

        print("Error: Title cannot be empty.")


def get_valid_amount():
    while True:
        user_input = input(
            "Enter amount (or 'cancel' to go back): "
        ).strip()

        if user_input.lower() == "cancel":
            return None

        try:
            amount = float(user_input)

            if math.isfinite(amount) and amount > 0:
                return amount

            print("Error: Amount must be a positive number.")

        except ValueError:
            print("Error: Please enter a valid number.")


def select_category():
    print("\nSelect a category:")

    for index, category in enumerate(CATEGORIES, start=1):
        print(f"{index}. {category}")

    while True:
        choice = input("Enter category number (or 'cancel' to go back): ").strip()

        if choice.lower() == "cancel":
            return None

        try:
            choice = int(choice)

            if 1 <= choice <= len(CATEGORIES):
                return CATEGORIES[choice - 1]

            print("Error: Please select a number from 1 to 5.")

        except ValueError:
            print("Error: Please enter a valid number.")


def add_expense():
    print("\n--- Add Expense ---")

    title = get_valid_title()

    if title is None:
        print("Adding expense cancelled.")
        return

    amount = get_valid_amount()

    if amount is None:
        print("Adding expense cancelled.")
        return

    category = select_category()

    if category is None:
        print("Adding expense cancelled.")
        return

    expense = {
        "title": title,
        "amount": amount,
        "category": category,
        "date": date.today().isoformat()
    }

    expenses.append(expense)

    print("\nExpense added successfully!")


def view_expenses():
    print("\n--- All Expenses ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    print("-" * 65)
    print(f"{'ID':<5}{'Title':<20}{'Category':<15}{'Amount':>12}{'Date':>18}")
    print("-" * 65)

    total = 0
    
    for index, expense in enumerate(expenses, start=1):
        print(
            f"{index:<5}"
            f"{(expense['title'][:17] + '...') if len(expense['title']) > 20 else expense['title']:<20}"
            f"{expense['category']:<15}"
            f"${expense['amount']:>11.2f}"
            f"{expense['date']:>18}"
        )

        total += expense["amount"]

    print("-" * 65)
    print(f"{'Grand Total:':<35}${total:>11.2f}")


def view_summary():
    print("\n--- Spending Summary ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    category_totals = {
        category: 0.0 for category in CATEGORIES
    }

    total = sum(expense["amount"] for expense in expenses)

    for expense in expenses:
        category_totals[expense["category"]] += expense["amount"]

    sorted_categories = sorted(
        category_totals.items(),
        key=lambda item: item[1],
        reverse=True
    )

    print("-" * 50)
    print(f"{'Category':<15}{'Total':>15}{'Percentage':>15}")
    print("-" * 50)

    for category, amount in sorted_categories:
        percentage = (amount / total) * 100

        print(
            f"{category:<15}"
            f"${amount:>14.2f}"
            f"{percentage:>14.2f}%"
        )

    print("-" * 50)
    print(f"{'Overall Total:':<15}${total:>14.2f}")


def delete_expense():
    print("\n--- Delete Expense ---")

    if not expenses:
        print("No expenses to delete.")
        return

    view_expenses()

    while True:
        try:
            expense_id = input(
                "\nEnter expense ID to delete (0 to cancel): "
            ).strip()

            if expense_id == "0":
                print("Deletion cancelled.")
                return

            expense_id = int(expense_id)

            if 1 <= expense_id <= len(expenses):
                deleted = expenses.pop(expense_id - 1)
                print(f"{deleted['title']} deleted successfully!")
                return

            print("Invalid ID. Please try again.")

        except ValueError:
            print("Please enter a valid number.")


def main():
    while True:
        print("\n===== Personal Expense Tracker =====")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary by Category")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("\nChoose an option (1-5): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            view_summary()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please select 1-4.")


if __name__ == "__main__":
    main()
