from database.db import get_connection
from models.book import Book

class LibraryService:
    def __init__(self):
        self.conn = get_connection()

    def add_book(self, book: Book):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO books (title, author, isbn, copies) VALUES (?, ?, ?, ?)",
            (book.title, book.author, book.isbn, book.copies)
        )
        self.conn.commit()
        print(f"Book '{book.title}' added successfully!")

    def remove_book(self, isbn: str):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM books WHERE isbn=?", (isbn,))
        self.conn.commit()
        print(f"Book with ISBN {isbn} removed successfully!")

    def search_book(self, title: str):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM books WHERE title LIKE ?", ('%'+title+'%',))
        return cursor.fetchall()

    def list_books(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM books")
        return cursor.fetchall()
