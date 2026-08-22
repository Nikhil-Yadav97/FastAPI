from fastapi import FastAPI
import time
import asyncio
app=FastAPI()


# sync operation
@app.get("/home")
def dboperation():

    print("operation started\n")
    # blocking operation
    time.sleep(3)
    print("done operation\n")


@app.get("/asyncoper")
async def dbcall():
    print("executing query\n")
    # wait for 3 sec then exe next liness
    await asyncio.sleep(3)
    print("inserting values")
    print("query executed successfully\n")