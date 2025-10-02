from pydantic import BaseModel,EmailStr,Field
from typing import Optional,Literal
from datetime import datetime



# For CREATE requests
class PostCreate(BaseModel):
    title: str
    content: str
    published: Optional[bool] = True

# For UPDATE requests  
class PostUpdate(BaseModel):
    title: Optional[str] = None
    content: Optional[str] = None
    published: Optional[bool] = None

# For ALL responses
class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    published: bool
    created_at: datetime
    owner_id: int  # ← Add this to show who owns the post
    
    # Optional: Include full owner details
    owner: "UserResponse " # ← Add this to show owner's email, created_at, etc
    
    class Config:
        from_attributes = True

class PostOut(BaseModel):
    Post: PostResponse
    votes: int

    class Config:
        orm_mode = True



class UserCreate(BaseModel):
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    id:int
    email:EmailStr
    created_at:datetime

    class Config:
        from_attributes=True


class UserLogin(BaseModel):
    email:EmailStr
    password:str


#schema to verify token

class Token(BaseModel):
    access_token:str
    token_type:str


class TokenData(BaseModel):
    id:Optional[str]=None



#for input
class VoteSchema(BaseModel):
    post_id: int  # ← No constraints on post_id (can be any post ID like 10, 25, etc.)
    dir: int = Field(le=1, ge=0)  # ← Constraints on dir (only 0 or 1)
    