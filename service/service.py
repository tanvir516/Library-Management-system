from fastapi import HTTPException
from repository.repository import BookRepository
from schema import BookCreate, BookUpdate, BookResponse
from model.book import Book


class BookService:
    def __init__(self):
        self.repo = BookRepository()

    def add_book(self, data: BookCreate):
        book = self.repo.add_book(Book(**data.model_dump()))
        return BookResponse.model_validate(book)

    def update_book(self, isbn: str, data: BookUpdate):
        book = self.repo.update_book(isbn, data.model_dump(exclude_unset=True))
        if not book:
            raise HTTPException(404, "Book not found")
        return BookResponse.model_validate(book)

    def get_book(self, isbn: str):
        book = self.repo.get_book(isbn)
        if not book:
            raise HTTPException(404, "Book not found")
        return BookResponse.model_validate(book)

    def get_available_books(self):
        return [BookResponse.model_validate(b) for b in self.repo.get_available_books()]

    def delete_book(self, isbn: str):
        if not self.repo.delete_book(isbn):
            raise HTTPException(404, "Book not found")
        return {"message": "Book deleted"}