from typing import Union,List,Optional

from fastapi import FastAPI, Response, status, HTTPException,APIRouter,Depends
from psycopg.rows import dict_row
from schemas import PostCreate, PostUpdate, PostResponse,UserCreate,UserResponse,PostOut
from post_model import Post,PostUser,Vote
from utils import hash
from oauth2 import create_access_token,verify_access_token,get_current_user
from sqlalchemy.orm import Session,sessionmaker
from sqlalchemy import func
from basics import engine

SessionLocal = sessionmaker(bind=engine)  # Creates a session factory
session = SessionLocal()  # Creates actual session instance

app = FastAPI()
router=APIRouter(
    prefix="/posts",
    tags=['Posts']
)


@router.get("")
# async def getposts(current_user:int=Depends(get_current_user),
#                    limit:int=10,skip:int=0,search:Optional[str]="")-> List[PostResponse]:
    
async def getposts(current_user:int=Depends(get_current_user),
                   limit:int=10,skip:int=0,search:Optional[str]="")->List[PostOut]:
#     conn = get_db_connection()  # Use the renamed function
#     cursor = conn.cursor()
#     cursor.execute("SELECT * from posts")  # execute doesn't return results
#     posts = cursor.fetchall()  # Use fetchall() to get results
#     cursor.close()
#     conn.close()
#    # print(posts)
    # all_posts=session.query(Post).all()
    all_posts=session.query(Post).filter(Post.title.contains(search)).limit(limit).offset(skip).all()

    results= session.query(Post, func.count(Vote.post_id).label("votes")).join(Vote,
        Vote.post_id==Post.id,isouter=True).group_by(Post.id).filter(Post.title.contains(search)).limit(limit).offset(skip).all()
    print(results)

    # return all_posts

    return results
    
    


@router.post("",status_code=status.HTTP_201_CREATED)
# async def createposts(payload: dict= Body(...)):
#     print(payload)
#     return {"new_post":f"title {payload['title']}  content: {payload['content']}"}

async def createposts(new_post: PostCreate,current_user:int=Depends(get_current_user))-> PostResponse:
    # conn = get_db_connection()  # Use the renamed function
    # cursor = conn.cursor()
    # cursor.execute("""INSERT into POSTS (title, content,published) VALUES(%s,%s,%s)RETURNING * """,
    #                (new_post.title,new_post.content,new_post.published))
    
    # created_post=cursor.fetchone()
    # conn.commit()
    # cursor.close()
    # conn.close()
    # print(new_post)
    # print(new_post.model_dump())
    # post_dict=new_post.model_dump()
    # post_dict['id']=randrange(0,1000000)
    # my_posts.append(post_dict)
 
    print(current_user.email)
    # Create SQLAlchemy Post object from Pydantic data
    db_post = Post(
        title=new_post.title,
        content=new_post.content,
        published=new_post.published,
        owner_id=current_user.id

    )
    
    # Add to session and commit
    session.add(db_post)
    session.commit()
    session.refresh(db_post)  # Get the generated ID and created_at
    
    # Convert SQLAlchemy object to Pydantic response
    return PostResponse.model_validate(db_post)
    


@router.get("/{id}")
async def get_post(id: int,current_user:int=Depends(get_current_user)) -> PostOut:  # ← Right!
    # conn = get_db_connection()  # Use the renamed function
    # cursor = conn.cursor()
    # cursor.execute("""SELECT * from posts where id = %s""", (id,))  # ✅ Note the comma!
    # post=cursor.fetchone()
    # cursor.close()
    # conn.close()
    # if not post:
    #     raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'post with {id} not found')
    #     # response.status_code=status.HTTP_404_NOT_FOUND
    #     # return {'message':f'post with {id} not found'}


    # single_post = session.query(Post).filter_by(id=id).first()

    single_post = session.query(Post, func.count(Vote.post_id).label("votes")).join(
    Vote, 
    Vote.post_id == Post.id, 
    isouter=True
       ).group_by(Post.id).filter(Post.id == id).first()

    if not single_post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f'post with {id} not found')
    
    # if single_post.owner_id != current_user.id:
    #     raise HTTPException(status_code=403, detail="Not authorized to perform this action")
    return single_post






@router.delete("/{id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(id:int, current_user:int=Depends(get_current_user)):
    # conn = get_db_connection()  # Use the renamed function
    # cursor = conn.cursor()
    # cursor.execute("""DELETE from posts where id=%s returning *""",(id,))
    # deleted_post=cursor.fetchone()
    # conn.commit()
    # # index=find_index(id)
    deleted_post = session.query(Post).filter_by(id=id).first()

    if deleted_post == None:  # ← Check BEFORE trying to delete
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail='post with that id does not exist')

    if deleted_post.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this post")

    session.delete(deleted_post)  # ← Only delete if post exists
    session.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)



@router.put("/{id}")
async def update_post(id: int, post: PostUpdate, current_user:int=Depends(get_current_user)) -> PostResponse:
    # Get the existing post FIRST
    existing_post = session.query(Post).filter_by(id=id).first()
    
    if not existing_post:
        raise HTTPException(status_code=404, detail='post with that id does not exist')
    
    # Check authorization BEFORE updating
    if existing_post.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this post")
    
    # Now safe to update
    update_data = post.model_dump(exclude_unset=True)
    session.query(Post).filter_by(id=id).update(update_data)
    session.commit()
    
    # Get updated post
    updated_post = session.query(Post).filter_by(id=id).first()
    return PostResponse.model_validate(updated_post)