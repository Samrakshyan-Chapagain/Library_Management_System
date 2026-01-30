from datetime import datetime

class Transaction:
    def __init__(self, user_id, book_id, issue_date, due_date, return_date=None, fine=0):
        self.user_id = user_id
        self.book_id = book_id
        self.issue_date = issue_date
        self.due_date = due_date
        self.return_date = return_date
        self.fine = fine


    def is_overdue(self):
        if self.return_date is None and self.due_date:
            return datetime.now() > self.due_date
        return False

    def calculate_fine(self, per_day_fine=1):
        if self.return_date and self.return_date > self.due_date:
            delta = (self.return_date - self.due_date).days
            self.fine = delta * per_day_fine
        return self.fine
