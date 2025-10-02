from typing import Union,List,Optional

from fastapi import FastAPI, Response, status, HTTPException,APIRouter,Depends
from psycopg.rows import dict_row
from schemas import VoteSchema
from post_model import Vote,Post
from utils import hash
from oauth2 import create_access_token,verify_access_token,get_current_user
from sqlalchemy.orm import Session,sessionmaker
from basics import engine

SessionLocal = sessionmaker(bind=engine)  # Creates a session factory
session = SessionLocal()  # Creates actual session instance

app = FastAPI()



router=APIRouter(
    prefix="/vote",
    tags=['Vote']
)


@router.post("",status_code=status.HTTP_201_CREATED)
async def vote(vote:VoteSchema,current_user:int=Depends(get_current_user)):

    # Check if post exists FIRST
    post = session.query(Post).filter(Post.id == vote.post_id).first()
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Post with id: {vote.post_id} does not exist"
        )
    vote_query=session.query(Vote).filter(Vote.post_id==vote.post_id, Vote.user_id == current_user.id)
    found_vote=vote_query.first()
    if vote.dir==1:
        if found_vote:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail=f"user{current_user.id} has already voted on post{vote.post_id}")
        
        new_vote=Vote(post_id=vote.post_id,user_id=current_user.id)
        session.add(new_vote)
        session.commit()
        return {"message":"successfully added vote"}
    else:
        if not found_vote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vote does not exist")
        vote_query.delete(synchronize_session=False)
        session.commit()
        return {"message":"successfully deleted vote"}





    