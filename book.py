class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True

    def borrow(self):
        if self.is_available:
            self.is_available = False
            print(f"Borrowed '{self.title}' by {self.author}")
        else:
            print(f"'{self.title}' is currently unavailable.")

    def return_book(self):
        self.is_available = True
        print(f"Returned '{self.title}'")

book = Book("Python Crash Course", "Eric Matthes")
book.borrow()
book.borrow()
book.return_book()
book.borrow()