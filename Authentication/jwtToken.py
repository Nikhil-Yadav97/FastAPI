from jose import jwt,JWTError
from datetime import datetime,timedelta


SECRET_KEY="9760"
ALGORITHM="HS256"


def generate_token(user_id:str):

    payload={
        "sub":user_id,
        "exp":timedelta(minutes=30)+datetime.utcnow()
    }
    token=jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )
    return {"user":user_id,
            "token":token}


def verifytoken(token):

    try:
        payload=jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload
    except JWTError:
        return None

response=generate_token("nikhil")
token=response["token"]

print(verifytoken(token))