from jose import JWTError , jwt

from datetime import datetime,timedelta

from fastapi import Depends , status, HTTPException
from fastapi.security import OAuth2PasswordBearer

from sqlalchemy.orm import Session

from . import schemas, database ,models , config


outh2_scheme =OAuth2PasswordBearer(tokenUrl='login')

SECRET_KEY=f"{config.settings.secret_key}"

ALGORITHM=f"{config.settings.algorithm}"

ACCESS_TOKEN_EXPIRE_MINUTES=config.settings.access_token_expire_minute

def create_access_token(data:dict):
    to_encode=data.copy()

    expire=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp":expire})

    encoded_jwt=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

    return encoded_jwt


def verify_access_token(token:str,credential_exception):

    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])

        id:str=payload.get("user_id")

        if id is None:
            raise credential_exception
        
        token_data=schemas.TokenData(id=str(id))

    except JWTError:
        raise credential_exception
    
    return token_data
    
    
def get_current_user(token:str=Depends(outh2_scheme), db:Session=Depends(database.get_db)):

    credential_exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="could not validate credentials", headers={"WWW-Authenticate":"Bearer"})

    token_data= verify_access_token(token,credential_exception)

    current_user=db.query(models.User).filter(models.User.id==token_data.id).first()

    return current_user