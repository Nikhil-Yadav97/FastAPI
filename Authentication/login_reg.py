from fastapi import FastAPI,HTTPException
import bcrypt

app=FastAPI()

user={}

@app.post("/register")
def registeruser(username:str,password:str):
    hashed=bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

    user[username]=hashed

    return {"message":"User Registered Successfully"}


@app.post("/login")
def loginuser(username:str,password:str):

    if username not in user:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    isvalid=bcrypt.checkpw(
        password.encode(),
        user[username]
    )

    if isvalid:
        return {"message":"user authenticated"}
    else:
        raise HTTPException(
                    status_code=401,
                    detail="User not found"
                )
        