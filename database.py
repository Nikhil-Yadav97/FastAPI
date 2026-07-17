from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# creates session
db_url="mysql+pymysql://root:#nick9760@localhost:3306/Flipkart"
engine=create_engine(db_url)
session=sessionmaker(bind=engine,autoflush=False)