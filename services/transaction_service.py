from database.db import get_connection
from datetime import datetime, timedelta

class TransactionService:
    def __init__(self):
        self.conn = get_connection()

    def issue_book(self, user_id: int, book_id: int, loan_days: int):
        cursor = self.conn.cursor()

        # Check availability
        cursor.execute("SELECT copies FROM books WHERE id=?", (book_id,))
        book = cursor.fetchone()
        if not book or book[0] <= 0:
            print("Book not available!")
            return

        issue_date = datetime.now()
        due_date = issue_date + timedelta(days=loan_days)

        # Insert transaction
        cursor.execute(
            "INSERT INTO transactions (user_id, book_id, issue_date, due_date) VALUES (?, ?, ?, ?)",
            (user_id, book_id, issue_date.strftime("%Y-%m-%d"), due_date.strftime("%Y-%m-%d"))
        )

        # Reduce book copies
        cursor.execute("UPDATE books SET copies = copies - 1 WHERE id=?", (book_id,))
        self.conn.commit()
        print(f"Book {book_id} issued to User {user_id} (Due: {due_date.strftime('%Y-%m-%d')})")

    def return_book(self, transaction_id: int, per_day_fine: float = 1.0):
        cursor = self.conn.cursor()
        cursor.execute("SELECT book_id, due_date, return_date FROM transactions WHERE id=?", (transaction_id,))
        tx = cursor.fetchone()
        if not tx:
            print("Transaction not found!")
            return

        book_id, due_date_str, return_date = tx
        if return_date:
            print("Book already returned!")
            return

        return_date_obj = datetime.now()
        due_date_obj = datetime.strptime(due_date_str, "%Y-%m-%d")

        fine = 0
        if return_date_obj > due_date_obj:
            fine = (return_date_obj - due_date_obj).days * per_day_fine

        cursor.execute(
            "UPDATE transactions SET return_date=?, fine=? WHERE id=?",
            (return_date_obj.strftime("%Y-%m-%d"), fine, transaction_id)
        )
        cursor.execute("UPDATE books SET copies = copies + 1 WHERE id=?", (book_id,))
        self.conn.commit()
        print(f"Book {book_id} returned. Fine: ${fine}")
