from fastapi import APIRouter,status, HTTPException, Response,FastAPI,Depends
from schemas import UserLogin,UserResponse,Token

from typing import Optional, List,Union
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from post_model import Post,PostUser

from utils import hash, verify
from oauth2 import create_access_token


router= APIRouter(
    tags=['Authentication']

)


from sqlalchemy.orm import Session,sessionmaker
from basics import engine

SessionLocal = sessionmaker(bind=engine)  # Creates a session factory
session = SessionLocal()  # Creates actual session instance


app = FastAPI()
@router.post("/login",response_model=Token)
def login(user_credentials:OAuth2PasswordRequestForm=Depends()):
    user=session.query(PostUser).filter(PostUser.email==user_credentials.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Invalid credentials")
    
    if not verify(user_credentials.password, user.password):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=f"Invalid credentials")
        
    #create a token
    #return a token

    access_token=create_access_token(data={"user_id":user.id})
    return{"access_token":access_token, "token_type":"bearer"}