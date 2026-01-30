class Book:
    def __init__(self, title, author, isbn, copies):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies = copies

    def add_copy(self, num=1):
        self.copies += num

    def remove_copy(self, num=1):
        if num > self.copies:
            raise ValueError("Not enough copies available")
        self.copies -= num

    def is_available(self):
        return self.copies > 0

    def __str__(self):
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | Copies: {self.copies}"
