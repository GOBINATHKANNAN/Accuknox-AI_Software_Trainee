
import requests
import sqlite3

url = "https://openlibrary.org/search.json?q=python&limit=5"

response = requests.get(url, timeout=10)
response.raise_for_status()
data = response.json()

books = data["docs"]

conn = sqlite3.connect("books.db")
curr = conn.cursor()

curr.execute("""
CREATE TABLE IF NOT EXISTS books(
    title TEXT,
    author TEXT,
    year INTEGER,
    UNIQUE(title, author, year)
)
""")

for book in books:
    title = book.get("title", "Unknown")
    author = book.get("author_name", ["Unknown"])
    year = book.get("first_publish_year")

    author = ", ".join(author)

    curr.execute(
        "INSERT OR IGNORE INTO books (title, author, year) VALUES (?, ?, ?)",
        (title, author, year)
    )

    print("Title:", title)
    print("Author:", author)
    print("Year:", year)
    print("-" * 40)

conn.commit()

print("\n===== SAVED BOOKS =====")

curr.execute("SELECT title, author, year FROM books")
rows = curr.fetchall()

for row in rows:
    print(row[0], "|", row[1], "|", row[2])

print("\nTotal rows:", len(rows))

conn.close()
