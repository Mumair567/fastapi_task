from fastapi import FastAPI,HTTPException
from models.schema import Add_Book,get_book
import asyncio
import http
app=FastAPI()

@app.get("/")
async def root_func():
    return{
        "message": "Welcome to our Book shop "
    }
books = [
    {"id": 1, "title": "Clean Code", "author": "Robert C. Martin", "year": 2008},
    {"id": 2, "title": "The Pragmatic Programmer", "author": "Andrew Hunt", "year": 1999}
]

# Get all books 

@app.get("/booklist/",response_model=list[get_book])
async def all_books():
    try:
        if not books:
            return[]
        return books
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred: ")

# Get book by id (path parameter)

@app.get("/book/{book_id}",response_model=get_book)
async def book(id:int):
    try:
        for bookid in books:
            if bookid["id"]==id:
                return bookid
        raise HTTPException(status_code=404,detail=f"Book not found")
    except Exception as e:
        raise HTTPException(status_code=500,detail=f" error occurred")
    
# create books 

@app.post("/createbooks/")
async def add_book(book: Add_Book):
    try:
        next_id = max([b["id"] for b in books], default=0) + 1
        new_book = {"id": next_id, "title": book.title, "author": book.author, "year": book.year}
        books.append(new_book)
        return new_book
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"An error occurred")
