from fastapi import FastAPI,Depends
from models import Product
from database import session,engine
import database_models
from sqlalchemy.orm import Session
# object of class FastAPI
app=FastAPI()

# create table using models created using Base class
database_models.Base.metadata.create_all(bind=engine)

# pydantic format
products=[
    Product(id=1,name="laptop",price=70000.00,stock=50),
    Product(id=2,name="mobile",price=30000.00,stock=100),
    Product(id=3,name="ps5",price=55000.00,stock=10)]


def get_db():
    db=session()
    try:
        yield db
    finally:
        db.close()

# instead use Depends to inject connectin in everywhere you want 
# def init_db():
#     db=session()
#     count=db.query(database_models.Product).count()
    
#     if count==0:
#         for product in products:
#             # converting pydantic obj to sqlalchemy obj then insert to relation
#             # model_dump convt obj to dict ** converts dict to key value pairs
#             db.add(database_models.Product(**product.model_dump()))
#             db.commit()

# init_db()
# decorator
@app.get("/")
def home():
    return "This is Home Page"

@app.get("/products")
def home(db:Session=Depends(get_db)):
    products=db.query(database_models.Product).all()
    return products

@app.get("/products/{id}")
def findbyid(id:int,db:Session=Depends(get_db)):
    product=db.query(database_models.Product).filter(database_models.Product.id==id).all()
    if product:
        return product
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

