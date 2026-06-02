from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
from app.database import get_db
from app.schemas.review_schema import ReviewCreate, ReviewOut
from app.utils.auth import get_current_user, require_admin

router = APIRouter(prefix="/reviews", tags=["Reviews"])


@router.post("/", response_model=ReviewOut, status_code=201)
def create_review(review: ReviewCreate, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    movie = db.execute(text("SELECT id FROM movies WHERE id = :id"), {"id": review.movie_id}).fetchone()
    if not movie:
        raise HTTPException(status_code=404, detail="Movie not found")

    existing = db.execute(
        text("SELECT id FROM reviews WHERE movie_id = :m AND user_id = :u"),
        {"m": review.movie_id, "u": current_user.id}
    ).fetchone()
    if existing:
        raise HTTPException(status_code=400, detail="You already reviewed this movie")

    db.execute(
        text("INSERT INTO reviews (movie_id, user_id, rating, content) VALUES (:movie_id, :user_id, :rating, :content)"),
        {"movie_id": review.movie_id, "user_id": current_user.id, "rating": review.rating, "content": review.content}
    )
    db.commit()
    new_id = db.execute(text("SELECT last_insert_rowid() as id")).fetchone().id
    row = db.execute(
        text("""
            SELECT r.*, u.username FROM reviews r
            JOIN users u ON r.user_id = u.id
            WHERE r.id = :id
        """),
        {"id": new_id}
    ).fetchone()
    return dict(row._mapping)


@router.get("/movie/{movie_id}", response_model=List[ReviewOut])
def get_movie_reviews(movie_id: int, db: Session = Depends(get_db)):
    rows = db.execute(
        text("""
            SELECT r.*, u.username FROM reviews r
            JOIN users u ON r.user_id = u.id
            WHERE r.movie_id = :movie_id
            ORDER BY r.created_at DESC
        """),
        {"movie_id": movie_id}
    ).fetchall()
    return [dict(r._mapping) for r in rows]


@router.delete("/{review_id}")
def delete_review(review_id: int, db: Session = Depends(get_db), current_user=Depends(get_current_user)):
    review = db.execute(text("SELECT * FROM reviews WHERE id = :id"), {"id": review_id}).fetchone()
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    if review.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not allowed")
    db.execute(text("DELETE FROM reviews WHERE id = :id"), {"id": review_id})
    db.commit()
    return {"message": "Review deleted"}
