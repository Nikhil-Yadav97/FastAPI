from fastapi import FastAPI,Depends
import time
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:FastAPI):
    print("connecting to mongo db")
    print("connecting to redis")

    yield

    print("closing mongodb connection")
    print("closing redis connection")

app=FastAPI(lifespan=lifespan)

# middleware
@app.middleware("http")
async def timing_middleware(request , call_next):
    startTime=time.time()

    response=await call_next(request)
    endTime=time.time()

    print(f"request Time is ${endTime-startTime:.4f}")
    return response;

def getinfo():
    return {"name":"Nikhil",
            "age":21,
            "hobbies":["watchingFootball","playing Chess"]
            }

# demonstration of how Depends works
@app.get("/")
def getuser(user=Depends(getinfo)):
    return {"user":user}

@app.get("/login")
def getUser():
    return {"user":"Nikhil"}