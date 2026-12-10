from sqlalchemy import Column, String, Integer, ForeignKey
from database import Base


class Borrow(Base):
    __tablename__ = "borrow_list"

    id = Column(Integer, primary_key=True, autoincrement=True)
    book_id = Column(Integer, ForeignKey("book_list.id"), nullable=False)
    borrower_name = Column(String(100), nullable=False)
    borrow_date = Column(String(50))
    return_date = Column(String(50), nullable=True)