from models.user import User

class StudentMember(User):
    def get_borrow_limit(self):
        return 3

    def get_loan_duration(self):
        return 14  # days

class FacultyMember(User):
    def get_borrow_limit(self):
        return 5

    def get_loan_duration(self):
        return 28  # days
