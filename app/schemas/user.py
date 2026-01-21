from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    username:str
    email: EmailStr
    password: str
    role: str

class UserOut(BaseModel):
    id: int
    username:str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True

class LoginCreate(BaseModel):
    email:EmailStr
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str = "bearer"
