
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import  BaseModel, Field
from typing import Optional, List,Union
from random import randrange
import psycopg
from psycopg.rows import dict_row
from schemas import PostCreate, PostUpdate, PostResponse,UserCreate,UserResponse
from post_model import Post,PostUser
from config import settings

from utils import hash

from sqlalchemy.orm import Session,sessionmaker
from basics import engine
from routers import post, user,auth,vote
SessionLocal = sessionmaker(bind=engine)  # Creates a session factory
session = SessionLocal()  # Creates actual session instance



app = FastAPI()
# def get_db_connection():
#     # Try with most basic connection first
#     try:
#         # Update with your actual PostgreSQL password
#         conn = psycopg.connect(
#             host="localhost",
#             port="5432", 
#             dbname="fastapi",
#             user="postgres",
#             password="Sarabjot@123",
#             row_factory=dict_row 
#         )
        
#         print("✅ Database connected successfully!")
        
#         return conn
#     except Exception as e:
#         print(f"❌ Database connection failed: {e}")
#         print("\nMake sure:")
#         print("1. PostgreSQL is installed and running")
#         print("2. Password is correct")
#         print("3. PostgreSQL is accepting connections on localhost:5432")






# my_posts=[{"title":"title of post1", "content":"content of post 1","id": 1,}, {"title":"favorite foods", "content":"i like pizza","id":2}]


# def find_index(id):
#     for i, p in enumerate(my_posts):
#         if p['id']==id:
#             return i


# def find_post(id):
#     for p in my_posts:
#         if p["id"]==id:
#             return p


origins=["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




app.include_router(post.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)


@app.get("/")
async def read_root():
    return {"Hello": "World"}






