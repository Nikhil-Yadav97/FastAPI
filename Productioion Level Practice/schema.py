from pydantic import BaseModel ,Field,EmailStr

class UserCreate(BaseModel):
    username:str=Field(min_length=3,max_length=30)
    email:EmailStr

    age:int=Field(ge=13,le=100)


class UserResponse(BaseModel):
    id:str
    username:str
    email:EmailStr

