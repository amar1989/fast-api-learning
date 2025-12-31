from .database import Base

from sqlalchemy import Column, Integer, String, Boolean ,ForeignKey

from sqlalchemy.orm import relationship

from sqlalchemy.sql.expression import text 
from sqlalchemy.sql.sqltypes import TIMESTAMP


class User(Base):
    __tablename__="users"
    id=Column(Integer,primary_key=True,nullable=False)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    created_at=Column(TIMESTAMP(timezone=True),nullable=False, server_default=text('now()'))

class Post(Base):
    __tablename__="posts"

    id=Column(Integer,primary_key=True,nullable=False)

    title=Column(String,primary_key=False,nullable=False)

    content=Column(String,primary_key=False,nullable=False)

    published=Column(Boolean,primary_key=False,nullable=False,server_default="TRUE")

    created_at=Column(TIMESTAMP(timezone=True),nullable=False, server_default=text('now()'))

    owner_id=Column(Integer,ForeignKey("users.id" , ondelete="CASCADE"),nullable=False)

    owner =relationship(User)


class Vote_Model(Base):
    __tablename__= "votes"

    user_id=Column(Integer, ForeignKey("users.id",ondelete="CASCADE"),primary_key=True)

    post_id=Column(Integer, ForeignKey("posts.id",ondelete="CASCADE"),primary_key=True)


