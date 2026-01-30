from abc import abstractmethod

class User():
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def get_borrow_limit(self):
        pass

    @abstractmethod
    def get_loan_duration(self):
        pass

    def __str__(self):
        return f"User: {self.name}"
