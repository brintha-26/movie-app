from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship

from app.database import Base


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)

    title = Column(String(200), nullable=False)
    genre = Column(String(100), nullable=True)
    rating = Column(Float, nullable=True)

    # relationship with Review (safe string reference)
    reviews = relationship(
        "Review",
        back_populates="movie",
        cascade="all, delete"
    )