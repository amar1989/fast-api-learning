from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

SQLALCHEMY_DATABASE_URL=f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}/{settings.database_name}"

engine=create_engine(SQLALCHEMY_DATABASE_URL)

session_local=sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base=declarative_base()


#this is for raw sql

# try:
#     conn=psycopg2.connect(host='localhost',database='fastapi',user='amarsingh',password='Dreamer',cursor_factory=RealDictCursor)

#     cursor=conn.cursor()

#     print("Database conection was successful")

# except Exception as error:
#     print("Connecting to database failed")
#     print("Error ",error)


def get_db():
    db= session_local()
    try:
        yield db
    finally:
        db.close()