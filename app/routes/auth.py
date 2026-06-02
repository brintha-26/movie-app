from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import text
from app.database import get_db
from app.schemas.user_schema import UserCreate, UserOut, Token
from app.utils.hash import hash_password, verify_password
from app.utils.jwt import create_access_token
from app.utils.auth import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/register", response_model=UserOut, status_code=201)
def register(user: UserCreate, db: Session = Depends(get_db)):
    # Check existing email
    existing = db.execute(
        text("SELECT id FROM users WHERE email = :email OR username = :username"),
        {"email": user.email, "username": user.username}
    ).fetchone()
    if existing:
        raise HTTPException(status_code=400, detail="Email or username already registered")

    hashed = hash_password(user.password)
    db.execute(
        text("""
            INSERT INTO users (email, username, hashed_password, full_name, phone_number,
                date_of_birth, address, city, country, profile_picture, role, is_active)
            VALUES (:email, :username, :hashed_password, :full_name, :phone_number,
                :date_of_birth, :address, :city, :country, :profile_picture, 'user', 1)
        """),
        {
            "email": user.email,
            "username": user.username,
            "hashed_password": hashed,
            "full_name": user.full_name,
            "phone_number": user.phone_number,
            "date_of_birth": str(user.date_of_birth) if user.date_of_birth else None,
            "address": user.address,
            "city": user.city,
            "country": user.country,
            "profile_picture": user.profile_picture,
        }
    )
    db.commit()
    new_user = db.execute(
        text("SELECT * FROM users WHERE username = :username"),
        {"username": user.username}
    ).fetchone()
    return new_user


@router.post("/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.execute(
        text("SELECT * FROM users WHERE username = :u OR email = :u"),
        {"u": form_data.username}
    ).fetchone()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    if not user.is_active:
        raise HTTPException(status_code=400, detail="Account is inactive")

    token = create_access_token({"sub": user.username, "role": user.role})
    return {"access_token": token, "token_type": "bearer", "user": user}


@router.get("/me", response_model=UserOut)
def get_me(current_user=Depends(get_current_user)):
    return current_user
