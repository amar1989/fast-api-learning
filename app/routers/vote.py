from fastapi import APIRouter,status ,HTTPException,Depends 
from .. import schemas ,database ,outh2 ,models
from sqlalchemy.orm import Session
router = APIRouter(
    prefix="/vote",
    tags=['vote']
)

@router.post("/",status_code=status.HTTP_201_CREATED)
def vote(vote_req:schemas.VoteSchema, db: Session = Depends(database.get_db), current_user:int=Depends(outh2.get_current_user)):

    post_query=db.query(models.Post).filter(models.Post.id==vote_req.post_id).first()

    if post_query is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"post with id {vote_req.post_id} does not exist")

    vote_query =db.query(models.Vote_Model).filter(models.Vote_Model.post_id==vote_req.post_id, models.Vote_Model.user_id == current_user.id)
    
    found_vote=vote_query.first()
    
    if(vote_req.dir==1):
        if found_vote:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"user {current_user.id} has already voted on post {vote_req.post_id}")
        
        new_vote=models.Vote_Model(post_id=vote_req.post_id,user_id=current_user.id)
        db.add(new_vote)
        db.commit()
        return {"message":"Successfully added vote"}

    else:
        if not found_vote:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND , detail=f"Vote does not exist with {vote_req.post_id} by user {vote_req.user_id}")
        
        vote_query.delete(synchronize_session=False)
        db.commit()
        return {"message":"Vote deleted successfully"}
