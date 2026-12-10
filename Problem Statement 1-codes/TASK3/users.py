import csv
import sqlite3

conn = sqlite3.connect("users.db")
curr = conn.cursor()
curr.execute("""
CREATE TABLE IF NOT EXISTS users (
    name TEXT,
    email TEXT UNIQUE
)
""")
with open("users.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["name"].strip()
        email = row["email"].strip()
        if not name or not email:
            continue

        curr.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )
        print("Processed:", name, email)

conn.commit()

print("\n===== USERS FROM DATABASE =====")
curr.execute("SELECT name, email FROM users")
users = curr.fetchall()

for user in users:
    print("Name:", user[0])
    print("Email:", user[1])
    print("-" * 30)

print("Total users:", len(users))
conn.close()
