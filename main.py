from fastapi import FastAPI
from models import Product
# object of class FastAPI
app=FastAPI()

# pydantic format
products=[
    Product(id=1,name="laptop",price=70000.00,stock=50),
    Product(id=2,name="mobile",price=30000.00,stock=100),
    Product(id=3,name="ps5",price=55000.00,stock=10)]

# decorator
@app.get("/")
def home():
    return "This is Home Page"

@app.get("/products")
def home():
    return products

@app.get("/products/{id}")
def findbyid(id:int):
    for item in products:
        if item.id==id:
            return item
    return "Product not found"


@app.post("/addProduct")
def appProduct(product:Product):
    products.append(product)