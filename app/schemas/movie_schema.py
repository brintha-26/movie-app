from pydantic import BaseModel
from typing import Optional, List, Any
from datetime import date, datetime


class MovieCreate(BaseModel):
    title: str
    original_title: Optional[str] = None
    overview: Optional[str] = None
    tagline: Optional[str] = None
    poster_path: Optional[str] = None
    backdrop_path: Optional[str] = None
    banner_url: Optional[str] = None
    release_date: Optional[date] = None
    runtime: Optional[int] = None
    status: Optional[str] = None
    language: Optional[str] = None
    vote_average: Optional[float] = 0.0
    vote_count: Optional[int] = 0
    popularity: Optional[float] = 0.0
    imdb_id: Optional[str] = None
    imdb_rating: Optional[float] = None
    imdb_link: Optional[str] = None
    budget: Optional[int] = None
    revenue: Optional[int] = None
    genres: Optional[List[str]] = None
    production_companies: Optional[List[Any]] = None
    production_countries: Optional[List[Any]] = None
    spoken_languages: Optional[List[Any]] = None
    cast: Optional[List[Any]] = None
    crew: Optional[List[Any]] = None
    keywords: Optional[List[str]] = None
    trailer_url: Optional[str] = None
    adult: Optional[bool] = False
    is_featured: Optional[bool] = False

class MovieUpdate(MovieCreate):
    title: Optional[str] = None

class MovieOut(BaseModel):
    id: int
    title: str
    original_title: Optional[str]
    overview: Optional[str]
    tagline: Optional[str]
    poster_path: Optional[str]
    backdrop_path: Optional[str]
    banner_url: Optional[str]
    release_date: Optional[date]
    runtime: Optional[int]
    status: Optional[str]
    language: Optional[str]
    vote_average: Optional[float]
    vote_count: Optional[int]
    popularity: Optional[float]
    imdb_id: Optional[str]
    imdb_rating: Optional[float]
    imdb_link: Optional[str]
    budget: Optional[int]
    revenue: Optional[int]
    genres: Optional[List[str]]
    production_companies: Optional[List[Any]]
    cast: Optional[List[Any]]
    crew: Optional[List[Any]]
    keywords: Optional[List[str]]
    trailer_url: Optional[str]
    adult: Optional[bool]
    is_featured: Optional[bool]
    created_at: Optional[datetime]

    class Config:
        from_attributes = True

class MovieListOut(BaseModel):
    movies: List[MovieOut]
    total: int
    page: int
    page_size: int
    total_pages: int
