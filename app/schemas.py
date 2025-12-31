from pydantic import BaseModel ,EmailStr ,Field
from datetime import datetime
from typing import Optional
from typing import TypeAlias


class UserCreateResponse(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime

    class Config:
        orm_mode=True

class UserResponse(BaseModel):
    id:int
    email:EmailStr


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class Post(PostBase):
    class Config:
        orm_mode=True


class PostResponse(PostBase):
    id: int
    created_at: datetime
    owner_id:int
    owner:UserResponse
    #model_config = {"from_attributes": True}

class PostOut(BaseModel):
    post:PostResponse
    votes:int
    model_config = {"from_attributes": True}

class UserCreate(BaseModel):
    email:EmailStr
    password:str


class UserLogin(BaseModel):
    email:EmailStr
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str

class TokenData(BaseModel):
    id:Optional[str]=None


class VoteSchema(BaseModel):
    post_id:int
    dir: int = Field(le=1)
