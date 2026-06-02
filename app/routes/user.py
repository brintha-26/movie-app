from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List, Optional
from app.database import get_db
from app.schemas.user_schema import UserOut, UserUpdate
from app.utils.auth import get_current_user, require_admin

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=List[UserOut])
def list_users(
    page: int = 1,
    page_size: int = 10,
    search: Optional[str] = None,
    db: Session = Depends(get_db),
    _=Depends(require_admin)
):
    offset = (page - 1) * page_size
    if search:
        rows = db.execute(
            text("""
                SELECT * FROM users
                WHERE (full_name LIKE :s OR username LIKE :s OR email LIKE :s)
                ORDER BY id DESC LIMIT :limit OFFSET :offset
            """),
            {"s": f"%{search}%", "limit": page_size, "offset": offset}
        ).fetchall()
    else:
        rows = db.execute(
            text("SELECT * FROM users ORDER BY id DESC LIMIT :limit OFFSET :offset"),
            {"limit": page_size, "offset": offset}
        ).fetchall()
    return rows


@router.get("/{user_id}", response_model=UserOut)
def get_user(user_id: int, db: Session = Depends(get_db), _=Depends(require_admin)):
    user = db.execute(text("SELECT * FROM users WHERE id = :id"), {"id": user_id}).fetchone()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserOut)
def update_user(
    user_id: int,
    update: UserUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    # Only admin or self can update
    if current_user.role != "admin" and current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Not allowed")
    db.execute(
        text("""
            UPDATE users SET full_name=:full_name, phone_number=:phone_number,
            date_of_birth=:date_of_birth, address=:address, city=:city,
            country=:country, profile_picture=:profile_picture
            WHERE id=:id
        """),
        {
            "full_name": update.full_name,
            "phone_number": update.phone_number,
            "date_of_birth": str(update.date_of_birth) if update.date_of_birth else None,
            "address": update.address,
            "city": update.city,
            "country": update.country,
            "profile_picture": update.profile_picture,
            "id": user_id
        }
    )
    db.commit()
    return db.execute(text("SELECT * FROM users WHERE id = :id"), {"id": user_id}).fetchone()


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db), _=Depends(require_admin)):
    db.execute(text("DELETE FROM users WHERE id = :id"), {"id": user_id})
    db.commit()
    return {"message": "User deleted"}
