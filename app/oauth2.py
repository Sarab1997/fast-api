from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jwt.exceptions import InvalidTokenError
from passlib.context import CryptContext
from pydantic import BaseModel
from schemas import UserLogin,UserResponse,TokenData
from post_model import Post,PostUser
from sqlalchemy.orm import Session,sessionmaker
from basics import engine
from config import settings

SessionLocal = sessionmaker(bind=engine)  # Creates a session factory
session = SessionLocal()  # Creates actual session instance
oauth2_scheme=OAuth2PasswordBearer(tokenUrl='login')
#SECRET KEY
#ALOGORITHM
#EXPIRATION TIME
# to get a string like this run:
#  openssl rand -hex 32

SECRET_KEY=settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES =settings.access_token_expire_minutes



def create_access_token(data:dict):
    to_encode=data.copy()

    expire=datetime.now(timezone.utc)+ timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp":expire})

    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return encoded_jwt




#so this function returns the id of the token

def verify_access_token(token:str, credentials_exception):
    #credentialexception is what our exception should be when the credentials do not match
    try:    
        payload=jwt.decode(token, SECRET_KEY,algorithms=[ALGORITHM])

        id:str=payload.get("user_id")

        if id is None:
            raise credentials_exception
        
        token_data=TokenData(id=str(id) )


    except InvalidTokenError :
        raise credentials_exception
    return token_data


# def get_current_user(token:str=Depends(oauth2_scheme)):
#     credentials_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"could not validate credentials",headers={"WWW-Authenticate":"Bearer"})

#     return verify_access_token(token,credentials_exception)



#this function can fetch the user from the database of that id if you want in future
# def get_current_user(token:str=Depends(oauth2_scheme)):
#     credentials_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail=f"could not validate credentials",headers={"WWW-Authenticate":"Bearer"})



    
#     token_data = verify_access_token(token,credentials_exception)

#     return token_data.id  # Extract the actual user ID



def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )
    
    token_data = verify_access_token(token, credentials_exception)
    
    # Query the database to get full user info
    user = session.query(PostUser).filter(PostUser.id == token_data.id).first()
    return user