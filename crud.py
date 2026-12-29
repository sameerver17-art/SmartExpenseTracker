
import sqlite3
import math

connection = sqlite3.connect("expenses.db")
cursor = connection.cursor()


# 1. Validate text input
def get_name(message):
    while True:
        name = input(message).strip()

        if name:
            return name

        print("This field cannot be empty!")


# 2. Validate amount
def get_amount():
    while True:
        try:
            amount = float(input("Enter amount: "))

            if not math.isfinite(amount) or amount <= 0:
                print("Enter a valid positive amount!")
                continue

            return amount

        except ValueError:
            print("Please enter a valid number!")


# 3. Add expense
def add_expense():
    name = get_name("Enter expense name: ")
    amount = get_amount()
    category = get_name("Enter category: ")

    cursor.execute("""
    INSERT INTO expenses (name, amount, category)
    VALUES (?, ?, ?)
    """, (name, amount, category))

    connection.commit()
    print("\nExpense added successfully!")


# 4. View expenses
def show_expenses():
    cursor.execute("SELECT * FROM expenses")
    records = cursor.fetchall()

    if not records:
        print("\nNo expenses found!")
        return

    print("\n========== ALL EXPENSES ==========")

    for record in records:
        print(
            f"ID: {record[0]} | "
            f"Name: {record[1]} | "
            f"Amount: Rs.{record[2]:.2f} | "
            f"Category: {record[3]}"
        )


# 5. Update expense
def update_expense():
    try:
        expense_id = int(input("Enter expense ID: "))

        if expense_id <= 0:
            print("Invalid expense ID!")
            return

    except ValueError:
        print("Enter a valid ID!")
        return

    cursor.execute(
        "SELECT * FROM expenses WHERE id = ?",
        (expense_id,)
    )

    record = cursor.fetchone()

    if record is None:
        print("Expense not found!")
        return

    print("Current expense:", record)

    new_amount = get_amount()

    cursor.execute("""
    UPDATE expenses
    SET amount = ?
    WHERE id = ?
    """, (new_amount, expense_id))

    connection.commit()
    print("Expense updated successfully!")


# 6. Delete expense
def delete_expense():
    try:
        expense_id = int(input("Enter expense ID: "))

        if expense_id <= 0:
            print("Invalid ID!")
            return

    except ValueError:
        print("Enter a valid ID!")
        return

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    connection.commit()

    if cursor.rowcount > 0:
        print("Expense deleted successfully!")
    else:
        print("Expense not found!")


# 7. Expense summary
def expense_summary():

    cursor.execute("""
    SELECT
        COUNT(*),
        COALESCE(SUM(amount), 0),
        COALESCE(AVG(amount), 0)
    FROM expenses
    """)

    result = cursor.fetchone()

    count = result[0]
    total = result[1]
    average = result[2]

    print("\n========== EXPENSE SUMMARY ==========")
    print("Total Transactions:", count)
    print(f"Total Spending: Rs.{total:.2f}")
    print(f"Average Expense: Rs.{average:.2f}")

    print("\n------ CATEGORY WISE SPENDING ------")

    cursor.execute("""
    SELECT category, SUM(amount)
    FROM expenses
    GROUP BY category
    ORDER BY SUM(amount) DESC
    """)

    categories = cursor.fetchall()

    if not categories:
        print("No expenses available.")
        return

    for category, amount in categories:
        print(f"{category}: Rs.{amount:.2f}")


# 8. Main menu
def main():

    while True:

        print("\n========== SMART EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Update Expense")
        print("4. Delete Expense")
        print("5. Expense Summary")
        print("6. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            show_expenses()

        elif choice == "3":
            update_expense()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            expense_summary()

        elif choice == "6":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Select 1 to 6.")


try:
    main()

except KeyboardInterrupt:
    print("\nApplication interrupted.")

finally:
    connection.close()
    print("Database connection closed.")
