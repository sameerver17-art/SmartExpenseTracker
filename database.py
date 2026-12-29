
import sqlite3

# Connect to database
connection = sqlite3.connect("expenses.db")

# Create cursor
cursor = connection.cursor()

# Create expenses table
cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    amount REAL NOT NULL,
    category TEXT NOT NULL
)
""")

cursor.execute("""
INSERT INTO expenses (name, amount, category)
VALUES (?, ?, ?)
""", ("Pizza", 250, "Food"))

cursor.execute("SELECT * FROM expenses")

records = cursor.fetchall()

print(records)
# Save changes
connection.commit()

# Close connection
connection.close()

print("Database created successfully!")
