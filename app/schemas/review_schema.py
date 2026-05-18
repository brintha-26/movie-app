from pydantic import BaseModel


class ReviewBase(BaseModel):
    rating: int
    comment: str | None = None
    movie_id: int


class ReviewCreate(ReviewBase):
    pass


class ReviewOut(ReviewBase):
    id: int
    user_id: int

    class Config:
        orm_mode = True