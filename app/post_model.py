from sqlalchemy.orm import DeclarativeBase, Mapped,mapped_column,relationship
from sqlalchemy import ForeignKey,Text
from typing import List
from sqlalchemy import func
from datetime import datetime
from app.basics import engine


class Base(DeclarativeBase):
    pass




class Post(Base):
    __tablename__="posts"
    id:Mapped[int]=mapped_column(primary_key=True,nullable=False)
    title:Mapped[str]=mapped_column(nullable=False)
    content:Mapped[str]=mapped_column(nullable=False)
    published:Mapped[bool]=mapped_column(default=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now(),nullable=False)
    owner_id: Mapped[int] = mapped_column(ForeignKey("postusers.id",ondelete="CASCADE"), nullable=False)
    owner: Mapped["PostUser"] = relationship(back_populates="posts")
   




class PostUser(Base):
    __tablename__="postusers"
    id:Mapped[int]=mapped_column(primary_key=True,nullable=False)
    email:Mapped[str]=mapped_column(nullable=False, unique=True)
    password:Mapped[str]=mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now(),nullable=False)
    posts: Mapped[List["Post"]] = relationship(back_populates="owner")

    phone_number:Mapped[str]=mapped_column(nullable=False)
    

class Vote(Base):
    __tablename__="votes"
    user_id:Mapped[int]=mapped_column(ForeignKey("postusers.id",ondelete="CASCADE"),primary_key=True,nullable=False)
    post_id:Mapped[int]=mapped_column(ForeignKey("posts.id",ondelete="CASCADE"),primary_key=True, nullable=False)


# Base.metadata.create_all(bind=engine)

