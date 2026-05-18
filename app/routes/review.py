from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.review import Review
from app.schemas.review_schema import ReviewCreate

router = APIRouter(prefix="/reviews", tags=["Reviews"])


# CREATE REVIEW
@router.post("/")
def create_review(review: ReviewCreate, db: Session = Depends(get_db)):
    new_review = Review(**review.dict(), user_id=1)  # later replace with auth user
    db.add(new_review)
    db.commit()
    db.refresh(new_review)
    return new_review


# GET ALL REVIEWS
@router.get("/")
def get_reviews(db: Session = Depends(get_db)):
    return db.query(Review).all()


# DELETE REVIEW
@router.delete("/{review_id}")
def delete_review(review_id: int, db: Session = Depends(get_db)):
    review = db.query(Review).filter(Review.id == review_id).first()

    if not review:
        raise HTTPException(status_code=404, detail="Review not found")

    db.delete(review)
    db.commit()
    return {"message": "Review deleted"}