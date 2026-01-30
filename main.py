from services.library_service import LibraryService
from services.user_service import UserService
from services.transaction_service import TransactionService
from models.book import Book
from models.member import StudentMember, FacultyMember
from models.librarian import Librarian

library_service = LibraryService()
user_service = UserService()
transaction_service = TransactionService()

def print_books(books):
    print("\n📚 Books List")
    print("-"*50)
    for b in books:
        print(f"ID: {b[0]} | Title: {b[1]} | Author: {b[2]} | ISBN: {b[3]} | Copies: {b[4]}")
    print("-"*50)

def print_users(users):
    print("\n👤 Users List")
    print("-"*50)
    for u in users:
        print(f"ID: {u[0]} | Name: {u[1]} | Role: {u[2]}")
    print("-"*50)

def main_menu():
    while True:
        print("\n📚 Library Management System")
        print("1. Add Book")
        print("2. Remove Book")
        print("3. Search Books")
        print("4. List All Books")
        print("5. Register User")
        print("6. List All Users")
        print("7. Issue Book")
        print("8. Return Book")
        print("9. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Title: ")
            author = input("Author: ")
            isbn = input("ISBN: ")
            copies = int(input("Copies: "))
            library_service.add_book(Book(title, author, isbn, copies))

        elif choice == "2":
            isbn = input("ISBN to remove: ")
            library_service.remove_book(isbn)

        elif choice == "3":
            title = input("Title to search: ")
            books = library_service.search_book(title)
            print_books(books)

        elif choice == "4":
            books = library_service.list_books()
            print_books(books)

        elif choice == "5":
            name = input("User name: ")
            role = input("Role (student/faculty/librarian): ").lower()
            user_service.register_user(name, role)

        elif choice == "6":
            users = user_service.list_users()
            print_users(users)

        elif choice == "7":
            user_id = int(input("User ID: "))
            book_id = int(input("Book ID: "))

            user_data = user_service.get_user(user_id)
            if not user_data:
                print("User not found!")
                continue

            role = user_data[2]
            if role == "student":
                user_obj = StudentMember(user_data[1])
            elif role == "faculty":
                user_obj = FacultyMember(user_data[1])
            else:
                user_obj = Librarian(user_data[1])

            transaction_service.issue_book(user_id, book_id, user_obj.get_loan_duration())

        elif choice == "8":
            tx_id = int(input("Transaction ID: "))
            transaction_service.return_book(tx_id)

        elif choice == "9":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main_menu()
