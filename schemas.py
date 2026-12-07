from pydantic import BaseModel, Field, ConfigDict, EmailStr, Field
from datetime import datetime



class UserBase(BaseModel):
    username: str = Field(min_length = 1, max_length = 50)
    email: EmailStr = Field(min_length=1, max_length=120)
class UserCreate(UserBase):
    pass
class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    image_file: str | None
    image_path: str



class PostBase(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    content:str =Field(min_length=1)
    

class PostCreate(PostBase):
    user_id: int


class PostUpdate(PostBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    data_posted: str


class PostResponse(PostBase):
    id: int
    user_id: int
    date_posted: datetime
    author: UserResponse