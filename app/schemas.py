from typing import Optional, Literal
from pydantic import BaseModel, EmailStr
from datetime import datetime

class UserBase(BaseModel):
    email: EmailStr
    password: str

class UserCreate(UserBase):
    pass

class UserResponse(BaseModel):
    email: EmailStr
    id: int
    created_at: datetime

    class Config:
        from_attributes=True

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class PostResponse(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: UserResponse
    class Config:
        from_attributes = True

class PostOut(BaseModel):
    Post: PostResponse
    votes: int

    class Config:
        from_attributes = True

# not in use at the moment, using OAuth2PasswordBearer for now
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# schema for the token
class Token(BaseModel):
    access_token : str
    token_type: str

class TokenData(BaseModel):
    id: Optional[int] = None


# schema for vote

class Vote(BaseModel):
    post_id : int
    # make sure the direction of vote is either 0 or 1
    dir: Literal[0,1]