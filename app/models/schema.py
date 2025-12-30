from pydantic import BaseModel

class Add_Book(BaseModel):
    title:str
    author:str
    year:int

class get_book(BaseModel):
    id:int
    title:str
    author:str
    year:int