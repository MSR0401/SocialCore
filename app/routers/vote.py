from fastapi import HTTPException, status, Depends, APIRouter
from .. import schemas, models, oauth2
from sqlalchemy.orm import Session
from ..database import get_db

router = APIRouter(
    prefix="/vote",
    tags=["Vote"]
)
    
@router.post("/", status_code=status.HTTP_200_OK)
def vote(vote: schemas.Vote, db: Session = Depends(get_db), current_user = Depends(oauth2.get_current_user)):

    # check if post with that id exsists or not
    post = db.query(models.Post).filter(models.Post.id == vote.post_id).first()

    if not post:
        raise HTTPException(404, f"Post with id: {vote.post_id} does not exist")

    vote_query = db.query(models.Vote).filter(
        models.Vote.post_id == vote.post_id, models.Vote.user_id==current_user.id)
    vote_found = vote_query.first()


    if vote_found:

        if(vote.dir==1):
            raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                                            detail=f"user #{current_user.id} has already voted on post with id {vote.post_id}")

        
        vote_query.delete(synchronize_session=False)
        db.commit()
        return {"message": "Vote deleted successfully"}



    else:
        if(vote.dir==1):
            new_vote = models.Vote(post_id=vote.post_id, user_id = current_user.id)
            db.add(new_vote)
            db.commit()
            return {"message": "Voted successfully"}

        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Vote does not exist")
