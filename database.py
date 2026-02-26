import sqlite3

def connect():
    return sqlite3.connect("library.db")

def create_tables():
    conn = connect()
    cursor = conn.cursor()

    # Books Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER,
        available INTEGER DEFAULT 1
    )
    """)

    # Members Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS members (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
    """)

    # Issued Books Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS issued_books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        member_id INTEGER,
        issue_date TEXT,
        FOREIGN KEY(book_id) REFERENCES books(id),
        FOREIGN KEY(member_id) REFERENCES members(id)
    )
    """)

    conn.commit()
    conn.close()
    
    
def add_book(title, author, year):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO books (title, author, year) VALUES (?, ?, ?)",
        (title, author, year)
    )

    conn.commit()
    conn.close()
    print("✅ Book added successfully!")   

def view_books():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    conn.close()

    if not books:
        print("⚠ No books found.")
        return

    print("\n📖 Book List:")
    for book in books:
        status = "Available" if book[4] == 1 else "Issued"
        print(f"ID: {book[0]} | {book[1]} by {book[2]} ({book[3]}) | {status}")
def add_member(name, email):
    conn = connect()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO members (name, email) VALUES (?, ?)",
            (name, email)
        )
        conn.commit()
        print("✅ Member added successfully!")
    except:
        print("⚠ Email already exists!")

    conn.close()    
from datetime import datetime

def issue_book(book_id, member_id):
    conn = connect()
    cursor = conn.cursor()

    # Check if book is available
    cursor.execute("SELECT available FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()

    if not book:
        print("⚠ Book not found.")
        conn.close()
        return

    if book[0] == 0:
        print("⚠ Book already issued.")
        conn.close()
        return

    # Mark book as issued
    cursor.execute("UPDATE books SET available = 0 WHERE id = ?", (book_id,))

    # Insert into issued_books table
    cursor.execute(
        "INSERT INTO issued_books (book_id, member_id, issue_date) VALUES (?, ?, ?)",
        (book_id, member_id, datetime.now().strftime("%Y-%m-%d"))
    )

    conn.commit()
    conn.close()

    print("📕 Book issued successfully!")  

def view_members():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM members")
    members = cursor.fetchall()
    conn.close()

    if not members:
        print("⚠ No members found.")
        return

    print("\n👥 Members List:")
    for member in members:
        print(f"ID: {member[0]} | Name: {member[1]} | Email: {member[2]}")   


def view_issued_books():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT issued_books.id, books.title, members.name, issued_books.issue_date
        FROM issued_books
        JOIN books ON issued_books.book_id = books.id
        JOIN members ON issued_books.member_id = members.id
    """)

    records = cursor.fetchall()
    conn.close()

    if not records:
        print("⚠ No issued books.")
        return

    print("\n📕 Issued Books:")
    for record in records:
        print(f"Issue ID: {record[0]} | Book: {record[1]} | Member: {record[2]} | Date: {record[3]}")

from datetime import datetime

def return_book(book_id):
    conn = connect()
    cursor = conn.cursor()

    # Check if book exists
    cursor.execute("SELECT available FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()

    if not book:
        print("⚠ Book not found.")
        conn.close()
        return

    if book[0] == 1:
        print("⚠ Book is already available.")
        conn.close()
        return

    # Make book available again
    cursor.execute("UPDATE books SET available = 1 WHERE id = ?", (book_id,))

    # Delete from issued table
    cursor.execute("DELETE FROM issued_books WHERE book_id = ?", (book_id,))

    conn.commit()
    conn.close()

    print("📗 Book returned successfully!")                     