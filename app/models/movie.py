from sqlalchemy import Column, Integer, String, Float, Boolean, Date, DateTime, Text, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    original_title = Column(String(255), nullable=True)
    overview = Column(Text, nullable=True)
    tagline = Column(String(500), nullable=True)
    poster_path = Column(String(500), nullable=True)
    backdrop_path = Column(String(500), nullable=True)
    banner_url = Column(String(500), nullable=True)
    release_date = Column(Date, nullable=True)
    runtime = Column(Integer, nullable=True)  # minutes
    status = Column(String(50), nullable=True)  # Released, Post Production, etc.
    language = Column(String(10), nullable=True)  # ISO 639-1 code
    
    # Ratings
    vote_average = Column(Float, default=0.0)
    vote_count = Column(Integer, default=0)
    popularity = Column(Float, default=0.0)
    imdb_id = Column(String(20), nullable=True)
    imdb_rating = Column(Float, nullable=True)
    imdb_link = Column(String(500), nullable=True)
    
    # Financial
    budget = Column(Integer, nullable=True)
    revenue = Column(Integer, nullable=True)
    
    # Metadata
    genres = Column(JSON, nullable=True)       # ["Action", "Drama"]
    production_companies = Column(JSON, nullable=True)
    production_countries = Column(JSON, nullable=True)
    spoken_languages = Column(JSON, nullable=True)
    cast = Column(JSON, nullable=True)         # [{"name": "Actor", "character": "Role", "profile_path": "..."}]
    crew = Column(JSON, nullable=True)         # [{"name": "Director", "job": "Director"}]
    keywords = Column(JSON, nullable=True)
    trailer_url = Column(String(500), nullable=True)
    
    adult = Column(Boolean, default=False)
    is_featured = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    reviews = relationship("Review", back_populates="movie")
