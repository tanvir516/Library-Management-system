from fastapi import APIRouter, status
from schema import BookCreate, BookUpdate
from service.service import BookService

router = APIRouter(prefix="/books", tags=["Book"])
service = BookService()


@router.post("/book", status_code=status.HTTP_201_CREATED)
def add_book(book: BookCreate):
    return service.add_book(book)


@router.get("/available")
def get_available_books():
    return service.get_available_books()


@router.get("/{isbn}")
def get_book(isbn: str):
    return service.get_book(isbn)


@router.put("/{isbn}")
def update_book(isbn: str, book: BookUpdate):
    return service.update_book(isbn, book)


@router.delete("/{isbn}")
def delete_book(isbn: str):
    return service.delete_book(isbn)