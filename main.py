from fastapi import FastAPI
from model.book import Book
from database import Base, engine
from router.book_controller import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management")
app.include_router(router)