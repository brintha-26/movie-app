from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
import os

from app.database import engine, Base, get_db

from app.models.movie import Movie
from app.models.user import User

from app.schemas.movie_schema import MovieCreate
from app.schemas.user_schema import UserCreate, UserLogin

from app.utils.hash import hash_password, verify_password
from app.utils.jwt import create_access_token
from app.utils.auth import admin_required

from app.routes.review import router as review_router


# CREATE TABLES
Base.metadata.create_all(bind=engine)

# FASTAPI APP
app = FastAPI()

# ROUTERS
app.include_router(review_router)


# HOME API
@app.get("/")
def home():
    return {"message": "Movie API Working"}


# CREATE MOVIE (ADMIN ONLY)
@app.post("/movies")
def create_movie(
    movie: MovieCreate,
    db: Session = Depends(get_db),
    user_data: dict = Depends(admin_required)
):

    new_movie = Movie(
        title=movie.title,
        genre=movie.genre,
        rating=movie.rating
    )

    db.add(new_movie)
    db.commit()
    db.refresh(new_movie)

    return {
        "message": "Movie created successfully",
        "data": new_movie
    }


# GET ALL MOVIES WITH SEARCH + PAGINATION
@app.get("/movies")
def get_movies(
    search: Optional[str] = None,
    page: int = 1,
    limit: int = 5,
    db: Session = Depends(get_db)
):

    query = db.query(Movie)

    # SEARCH
    if search:
        query = query.filter(
            Movie.title.ilike(f"%{search}%")
        )

    # PAGINATION
    offset = (page - 1) * limit

    movies = query.offset(offset).limit(limit).all()

    return {
        "page": page,
        "limit": limit,
        "total": query.count(),
        "data": movies
    }


# GET SINGLE MOVIE
@app.get("/movies/{movie_id}")
def get_movie(movie_id: int, db: Session = Depends(get_db)):

    movie = db.query(Movie).filter(
        Movie.id == movie_id
    ).first()

    if not movie:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    return movie


# UPDATE MOVIE
@app.put("/movies/{movie_id}")
def update_movie(
    movie_id: int,
    updated_movie: MovieCreate,
    db: Session = Depends(get_db),
    user_data: dict = Depends(admin_required)
):

    movie = db.query(Movie).filter(
        Movie.id == movie_id
    ).first()

    if not movie:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    movie.title = updated_movie.title
    movie.genre = updated_movie.genre
    movie.rating = updated_movie.rating

    db.commit()
    db.refresh(movie)

    return {
        "message": "Movie updated successfully",
        "data": movie
    }


# DELETE MOVIE
@app.delete("/movies/{movie_id}")
def delete_movie(
    movie_id: int,
    db: Session = Depends(get_db),
    user_data: dict = Depends(admin_required)
):

    movie = db.query(Movie).filter(
        Movie.id == movie_id
    ).first()

    if not movie:
        raise HTTPException(
            status_code=404,
            detail="Movie not found"
        )

    db.delete(movie)
    db.commit()

    return {
        "message": "Movie deleted successfully"
    }


# REGISTER USER
@app.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    hashed_password = hash_password(user.password)

    new_user = User(
        name=user.name,
        email=user.email,
        password=hashed_password,
        role="user"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully"
    }


# LOGIN USER
@app.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=400,
            detail="Invalid email"
        )

    if not verify_password(
        user.password,
        db_user.password
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid password"
        )

    access_token = create_access_token(
        data={
            "user_id": db_user.id,
            "role": db_user.role
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# RUN SERVER
if __name__ == "__main__":

    import uvicorn

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 8000))
    )