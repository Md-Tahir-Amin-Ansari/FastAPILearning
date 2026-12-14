from pydantic import BaseModel, Field, EmailStr

class UserCreate(BaseModel):
    username: str=Field(min_length=3, max_length=30)
    email: EmailStr
    password: str = Field(min_length = 8, max_length= 72)

# : for type declaration and = to default value assignment

class UserResponse(BaseModel):
    id: int
    username: str
    model_config = ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token: str
    token_type:str ="bearer"