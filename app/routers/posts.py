from random import randrange
import hashlib
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Response, status, Depends,APIRouter
import psycopg2
from passlib.context import CryptContext
from pydantic import BaseModel
from psycopg2.extras import RealDictCursor 
from sqlalchemy.orm import Session 
from sqlalchemy import func
from .. import models ,schemas,utils,outh2
from .. database import engine ,get_db 

router=APIRouter(
    prefix="/posts",
    tags=['posts']
)

@router.get("/sqlalchemy")
def test_posts(db:Session=Depends(get_db)):
    
    posts=db.query(models.Post).all()

    return {"data":posts}


@router.get("/",response_model=List[schemas.PostOut])
def get_posts(db:Session=Depends(get_db), limit:int=10, skip:int=0,search:Optional[str]=""):
    #cursor.execute(""" Select * from posts """)
    #posts=cursor.fetchall()
    posts=db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(skip).all()

    results=db.query(models.Post,func.count(models.Vote_Model.post_id).label("votes")).join(models.Vote_Model, models.Vote_Model.post_id == models.Post.id, isouter=True).group_by(models.Post.id).all()
    
    return [{"post": post, "votes": votes} for post, votes in results]

@router.post("/", status_code=status.HTTP_201_CREATED,response_model=schemas.PostResponse)
def create_posts(post: schemas.Post, db:Session=Depends(get_db) , current_user:int=Depends(outh2.get_current_user)):
    # print(post)
    # cursor.execute(""" INSERT INTO posts (title,content,published) values (%s,%s,%s) RETURNING * """, (post.title,post.content,post.published))
    
    # new_post=cursor.fetchone()

    # conn.commit()

   # new_post=models.Post(title=post.title,content=post.content,published=post.published)

    print(current_user.email)
    owner_id=current_user.id
    new_post=models.Post(owner_id=owner_id, **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post


# one good concept why do we need response as function parameter here - Answer is anything that server need we put those as function parameter here , server need response object to modify status code so we are passing that here.
@router.get("/{id}",response_model=schemas.PostOut)
def get_post(id: int, db:Session=Depends(get_db)):
    
    # cursor.execute(""" SELECT * from posts where id=%s """,(str(id)))
    # post=cursor.fetchone()

    #post=db.query(models.Post).filter(models.Post.id==id).first()

    results=db.query(models.Post,func.count(models.Vote_Model.post_id).label("votes")).join(models.Vote_Model, models.Vote_Model.post_id == models.Post.id, isouter=True).group_by(models.Post.id).filter(models.Post.id==id).first()

    print (results)
    if results is None:
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"message": f"Post with id {id} is not found"}
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} not found"
        )

    post, votes = results

    return {"post": post, "votes": votes}


@router.delete("/{id}")
def delete_post(id: int,db:Session=Depends(get_db), current_user:int=Depends(outh2.get_current_user)):
    
    # cursor.execute(""" DELETE from posts where id=%s RETURNING *""",(str(id)))
    # deleted_post=cursor.fetchone()

    
    post_query=db.query(models.Post).filter(models.Post.id==id)
   
    post=post_query.first()
   
    
    if post_query.first() == None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with id: {id} does not exist",
        )
    
    if current_user.id != post.owner_id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not authorized to perform requested action")
    
    post.delete(synchronize_session=False)
    
    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/{id}")
def update_post(id: int, post: schemas.Post,db:Session=Depends(get_db),current_user:int=Depends(outh2.get_current_user)):
    # cursor.execute (""" UPDATE posts set title=%s, content=%s,published=%s where id=%s RETURNING *""",(post.title,post.content,post.published,str(id)))
    # updated_post=cursor.fetchone()
    # conn.commit()

    
    post_query=db.query(models.Post).filter(models.Post.id==id)

    updated_post=post_query.first()

    if updated_post is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"post with id:{id} does not exist",
            )
    
    if(updated_post.owner_id!=current_user.id):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN , detail="Not authorized to perform requested action")
    
    post_query.update(post.dict(),synchronize_session=False)
    db.commit()

    return post_query.first()
