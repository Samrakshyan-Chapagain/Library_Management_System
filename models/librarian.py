from models.user import User

class Librarian(User):
    def get_borrow_limit(self):
        return 10

    def get_loan_duration(self):
        return 30  # days
