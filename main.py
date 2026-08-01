from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int

class BookResponse(BookCreate):
    id: int

books_db = []

@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate):
    book_count = 1

    new_book = {
        "id": book_count,
        "title": book.title,
        "author": book.author,
        "price": book.price,
        "pages": book.pages
    }

    books_db.append(new_book)
    book_count += 1

    return new_book


@app.get("/books/{id}", response_model=BookResponse)
def get_book(id: int):
    for book in books_db:
        if book["id"] == id:
            return book

    raise HTTPException(status_code=404, detail="Book not found")
