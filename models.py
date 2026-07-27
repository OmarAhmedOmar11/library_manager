
class Book:
    def __init__(self, id, title, author, category, isbn,is_borrowed=False, borrower=None, due_date=None):
        self.id = id
        self.title = title
        self.author = author
        self.category = category
        self.isbn = isbn
        self.is_borrowed = is_borrowed
        self.borrower = borrower
        self.due_date = due_date

    def get_type(self):
        return "Book"

    def __str__(self):
        status = f"Borrowed by {self.borrower} (due {self.due_date})" \
            if self.is_borrowed else "Available"
        return (f"[{self.id}] {self.get_type()}: '{self.title}' by "
                f"{self.author} | {self.category} | {status}")


class Ebook(Book):
    def __init__(self, id, title, author, category, isbn, file_size_mb=0,
                 is_borrowed=False, borrower=None, due_date=None):
        super().__init__(id, title, author, category, isbn,
                          is_borrowed, borrower, due_date)
        self.file_size_mb = file_size_mb

    def get_type(self):
        return "Ebook"

    def __str__(self):
        return super().__str__() + f" | {self.file_size_mb}MB"


class Magazine(Book):
    def __init__(self, id, title, author, category, isbn, issue_number=1,
                 is_borrowed=False, borrower=None, due_date=None):
        super().__init__(id, title, author, category, isbn,
                          is_borrowed, borrower, due_date)
        self.issue_number = issue_number

    def get_type(self):
        return "Magazine"

    def __str__(self):
        return super().__str__() + f" | Issue #{self.issue_number}"
