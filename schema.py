from typing import Optional
from pydantic import BaseModel


class BookCreate(BaseModel):
    isbn: str
    title: str
    author: str
    category: Optional[str] = None
    total_copies: int = 1
    available_copies: int = 1


class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    category: Optional[str] = None
    total_copies: Optional[int] = None
    available_copies: Optional[int] = None


class BookResponse(BaseModel):
    id: int
    isbn: str
    title: str
    author: str
    category: Optional[str]
    total_copies: int
    available_copies: int

    class Config:
        from_attributes = True