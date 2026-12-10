from database import SessionLocal
from model.book import Book


class BookRepository:
    def __init__(self):
        self.connection = SessionLocal()

    # 1. Record book
    def add_book(self, book: Book):
        self.connection.add(book)
        self.connection.commit()
        self.connection.refresh(book)
        return book

    # 2. Update book
    def update_book(self, isbn: str, data: dict):
        book = self.get_book(isbn)
        if book:
            for k, v in data.items():
                setattr(book, k, v)
            self.connection.commit()
            self.connection.refresh(book)
        return book

    # 3. Fetch book
    def get_book(self, isbn: str):
        return self.connection.query(Book).filter(Book.isbn == isbn).first()

    # 4. Available books
    def get_available_books(self):
        return self.connection.query(Book).filter(Book.available_copies > 0).all()

    # 5. Delete book
    def delete_book(self, isbn: str):
        book = self.get_book(isbn)
        if book:
            self.connection.delete(book)
            self.connection.commit()
            return True
        return False