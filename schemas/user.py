from pydantic import BaseModel , EmailStr , Field

class CreateUserRequest(BaseModel):
    username: str = Field(min_length=3 , max_length=30)
    email: EmailStr
    password:str = Field(min_length=6)