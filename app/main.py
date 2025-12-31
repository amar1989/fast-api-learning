
from random import randrange
from fastapi import FastAPI
from .database import engine ,get_db ,Base
from .routers import posts ,users ,auth,vote
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

origins=["https://www.google.com"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)
        
app.include_router(posts.router)
app.include_router(users.router)
app.include_router(auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return {"message": "Hello world"}