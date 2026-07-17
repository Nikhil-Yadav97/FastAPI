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
# products=[
#     Product(id=1,name="laptop",price=70000.00,stock=50),
#     Product(id=2,name="mobile",price=30000.00,stock=100),
#     Product(id=3,name="ps5",price=55000.00,stock=10)]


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
def allproducts(db:Session=Depends(get_db)):
    products=db.query(database_models.Product).all()
    return products

@app.get("/products/{id}")
def findbyid(id:int,db:Session=Depends(get_db)):
    product=db.query(database_models.Product).filter(database_models.Product.id==id).all()
    if product:
        return product
    return "Product not found"


@app.post("/addProduct")
def appProduct(product:Product,db:Session=Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return {
        "message": "Product added successfully",
        "product": product
    }

@app.put("/update")
def appProduct(id:int,product:Product,db:Session=Depends(get_db)):
    dbitem=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if dbitem:
            dbitem.name=product.name
            dbitem.price=product.price
            db.commit()
            return "updated successfully"
    return "not found item to update"

@app.delete("/delete")
def appProduct(id:int,db:Session=Depends(get_db)):
    # using first to delete one row if want to delete multirow 
    # have to iterate over list of product returned from .all() query
    product=db.query(database_models.Product).filter(database_models.Product.id==id).first()
    if product:
            db.delete(product)
            db.commit()
            return "deleted successfully"
    return "not found item to dekete"

