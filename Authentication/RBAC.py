from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from datetime import datetime, timedelta

app = FastAPI()

SECRET_KEY = "9760"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Keyed directly by username so users.get(form_data.username) works
users = {
    "nikhil": {"id": "1", "username": "nikhil", "role": "student"},
    "yadav": {"id": "2", "username": "yadav", "role": "teacher"},
}

def generate_token(user_id: str, role: str):
    payload = {
        "sub": user_id,
        "role": role,
        "exp": datetime.utcnow() + timedelta(minutes=30)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise HTTPException(status_code=401, detail="Invalid token")
        
        # Find user by ID
        user = next((u for u in users.values() if u["id"] == user_id), None)
        if user is None:
            raise HTTPException(status_code=401, detail="User not found")
        return user
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

def require_teacher(user=Depends(get_current_user)):
    if user["role"] != "teacher":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Teacher access required"
        )
    return user

@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = users.get(form_data.username)  # Now users.get("yadav") successfully finds the user!
    if not user:
        raise HTTPException(status_code=400, detail="Incorrect username or password")
    
    token = generate_token(user_id=user["id"], role=user["role"])
    return {"access_token": token, "token_type": "bearer"}

@app.get("/profile")
async def profile(user=Depends(require_teacher)):
    return user

@app.post("/grades")
async def add_grader(user=Depends(require_teacher)):
    return {
        "message": "Grade Added",
        "teacher": user["username"]
    }