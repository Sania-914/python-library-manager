from database import (
    create_tables,
    add_book,
    view_books,
    add_member,
    issue_book,
    return_book,
    view_members,
    view_issued_books
)

def menu():
    print("\n📚 ===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Add Member")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. View Members")
    print("7. View Issued Books")
    print("8. Exit")
    print("========================================")

create_tables()

while True:
    menu()
    choice = input("Enter your choice: ")

    if choice == "1":
        title = input("Enter book title: ")
        author = input("Enter author name: ")
        try:
            year = int(input("Enter publication year: "))
            add_book(title, author, year)
        except ValueError:
            print("⚠ Year must be a number!")

    elif choice == "2":
        view_books()

    elif choice == "3":
        name = input("Enter member name: ")
        email = input("Enter member email: ")
        add_member(name, email)

    elif choice == "4":
        try:
            book_id = int(input("Enter Book ID to issue: "))
            member_id = int(input("Enter Member ID: "))
            issue_book(book_id, member_id)
        except ValueError:
            print("⚠ IDs must be numbers!")

    elif choice == "5":
        try:
            book_id = int(input("Enter Book ID to return: "))
            return_book(book_id)
        except ValueError:
            print("⚠ ID must be a number!")

    elif choice == "6":
        view_members()

    elif choice == "7":
        view_issued_books()

    elif choice == "8":
        print("👋 Goodbye!")
        break

    else:
        print("⚠ Invalid choice. Please try again.")