from random import randrange
import hashlib
from typing import List, Optional
from fastapi import FastAPI, HTTPException, Response, status, Depends, APIRouter
import psycopg2
from passlib.context import CryptContext
from pydantic import BaseModel
from psycopg2.extras import RealDictCursor
from sqlalchemy.orm import Session
from .. import models ,schemas,utils
from .. database import engine ,get_db

router=APIRouter(
    prefix="/users",
    tags=['users']
)

@router.post("/", status_code=status.HTTP_201_CREATED,response_model=schemas.UserCreateResponse)
def create_user(user: schemas.UserCreate,db:Session=Depends(get_db)):
    
    # hash the password
    hashed_password=utils.hash_password(user.password)

    user_data = user.model_dump()          # ✅ Pydantic v2
    user_data["password"] = hashed_password

    new_user = models.User(**user_data)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}",response_model=schemas.UserCreateResponse)
def get_user(id:int,db:Session=Depends(get_db)):
    user=db.query(models.User).filter(models.User.id==id).first()

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"User with id {id} not found")
    
    return user

