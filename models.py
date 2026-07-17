from pydantic import BaseModel

# pydantic gives its own constructor and validates data
# to use pydantic validation inherit BaseModel
class Product(BaseModel):
    id:int
    name:str
    price:float
    stock:int
