from fastapi import FastAPI
from models import Product
from database import session,engine
import database_models
# object of class FastAPI
app=FastAPI()

# create table using models created using Base class
database_models.Base.metadata.create_all(bind=engine)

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
    db=session()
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
    return {
        "message": "Product added successfully",
        "product": product
    }

@app.put("/update")
def appProduct(id:int,product:Product):
    for i in range(len(products)):
        if products[i].id==id:
            products[i]=product
            return "updated successfully"
    return "not found item to update"

@app.delete("/delete")
def appProduct(id:int):
    for i in range(len(products)):
        if products[i].id==id:
            del products[i]
            return "deleted successfully"
    return "not found item to dekete"

