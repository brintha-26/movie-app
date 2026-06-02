from pydantic import BaseModel, field_validator
from typing import Optional
from datetime import datetime


class ReviewCreate(BaseModel):
    movie_id: int
    rating: float
    content: Optional[str] = None

    @field_validator("rating")
    @classmethod
    def rating_range(cls, v):
        if not 1 <= v <= 10:
            raise ValueError("Rating must be between 1 and 10")
        return v

class ReviewOut(BaseModel):
    id: int
    movie_id: int
    user_id: int
    rating: float
    content: Optional[str]
    created_at: Optional[datetime]
    username: Optional[str] = None

    class Config:
        from_attributes = True
