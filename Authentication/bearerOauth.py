from fastapi import FastAPI, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt

app = FastAPI()

SECRET_KEY = "change-this"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")


@app.post("/login")
async def login(
    form_data: OAuth2PasswordRequestForm = Depends()
):
    token = jwt.encode(
        {
            "sub": form_data.username
        },
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }


def get_current_user(
    token: str = Depends(oauth2_scheme)
):
    payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM]
    )

    return payload["sub"]


@app.get("/profile")
async def profile(
    user_id = Depends(get_current_user)
):
    return {
        "user_id": user_id
    }