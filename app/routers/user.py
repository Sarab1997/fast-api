
from typing import Union

from fastapi import FastAPI, Response, status, HTTPException,APIRouter

from psycopg.rows import dict_row
from schemas import PostCreate, PostUpdate, PostResponse,UserCreate,UserResponse
from post_model import Post,PostUser

from utils import hash

from sqlalchemy.orm import Session,sessionmaker
from basics import engine

SessionLocal = sessionmaker(bind=engine)  # Creates a session factory
session = SessionLocal()  # Creates actual session instance

router=APIRouter(
    prefix="/users",
    tags=['Users']
)

app = FastAPI()


@router.post("/",status_code=status.HTTP_201_CREATED)
async def create_user(new_user:UserCreate)-> UserResponse:

    #hash the  password =new_user.password

    hashed_password=hash(new_user.password)
    new_user.password=hashed_password

    created_user=PostUser(
        email=new_user.email,
        password=new_user.password
    )


    session.add(created_user)
    session.commit()
    session.refresh(created_user)  # Get the generated ID and created_at
    
    # Convert SQLAlchemy object to Pydantic response
    return UserResponse.model_validate(created_user)



@router.get("/{id}",status_code=status.HTTP_200_OK)
async def get_user(id:int)->UserResponse:
    user = session.query(PostUser).filter_by(id=id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'user with {id} not found')
    return UserResponse.model_validate(user)  # ← Right! Return Pydantic object
