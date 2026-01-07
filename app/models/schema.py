from pydantic import BaseModel,Field

class Add_Book(BaseModel):
    title:str=Field(min_length=50)
    author:str
    year:int

class get_book(BaseModel):
    id:int
    title:str
    author:str
    year:int