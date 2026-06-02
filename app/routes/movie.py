import json
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import Optional, List
from app.database import get_db
from app.schemas.movie_schema import MovieCreate, MovieUpdate, MovieOut, MovieListOut
from app.utils.auth import get_current_user, require_admin

router = APIRouter(prefix="/movies", tags=["Movies"])


def row_to_dict(row) -> dict:
    d = dict(row._mapping)
    for field in ["genres", "production_companies", "production_countries",
                  "spoken_languages", "cast", "crew", "keywords"]:
        if d.get(field) and isinstance(d[field], str):
            try:
                d[field] = json.loads(d[field])
            except Exception:
                d[field] = []
    return d


@router.get("/", response_model=MovieListOut)
def list_movies(
    page: int = Query(1, ge=1),
    page_size: int = Query(10, ge=1, le=100),
    search: Optional[str] = Query(None),
    genre: Optional[str] = Query(None),
    language: Optional[str] = Query(None),
    sort_by: Optional[str] = Query("popularity"),   # popularity, vote_average, release_date
    order: Optional[str] = Query("desc"),
    featured: Optional[bool] = Query(None),
    db: Session = Depends(get_db)
):
    offset = (page - 1) * page_size
    where_clauses = []
    params = {"limit": page_size, "offset": offset}

    if search:
        where_clauses.append("(title LIKE :search OR overview LIKE :search OR original_title LIKE :search)")
        params["search"] = f"%{search}%"
    if genre:
        where_clauses.append("genres LIKE :genre")
        params["genre"] = f"%{genre}%"
    if language:
        where_clauses.append("language = :language")
        params["language"] = language
    if featured is not None:
        where_clauses.append("is_featured = :featured")
        params["featured"] = 1 if featured else 0

    where_sql = ("WHERE " + " AND ".join(where_clauses)) if where_clauses else ""

    allowed_sort = {"popularity", "vote_average", "release_date", "title", "vote_count"}
    sort_col = sort_by if sort_by in allowed_sort else "popularity"
    order_dir = "DESC" if order.lower() == "desc" else "ASC"

    count_row = db.execute(
        text(f"SELECT COUNT(*) as cnt FROM movies {where_sql}"),
        params
    ).fetchone()
    total = count_row.cnt

    rows = db.execute(
        text(f"""
            SELECT * FROM movies {where_sql}
            ORDER BY {sort_col} {order_dir}
            LIMIT :limit OFFSET :offset
        """),
        params
    ).fetchall()

    movies = [row_to_dict(r) for r in rows]
    return {
        "movies": movies,
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": -(-total // page_size)
    }


@router.get("/featured", response_model=List[MovieOut])
def get_featured(db: Session = Depends(get_db)):
    rows = db.execute(
        text("SELECT * FROM movies WHERE is_featured = 1 ORDER BY popularity DESC LIMIT 10")
    ).fetchall()
    return [row_to_dict(r) for r in rows]


@router.get("/popular", response_model=List[MovieOut])
def get_popular(db: Session = Depends(get_db)):
    rows = db.execute(
        text("SELECT * FROM movies ORDER BY popularity DESC LIMIT 20")
    ).fetchall()
    return [row_to_dict(r) for r in rows]


@router.get("/top-rated", response_model=List[MovieOut])
def get_top_rated(db: Session = Depends(get_db)):
    rows = db.execute(
        text("SELECT * FROM movies WHERE vote_count > 0 ORDER BY vote_average DESC LIMIT 20")
    ).fetchall()
    return [row_to_dict(r) for r in rows]


@router.get("/{movie_id}", response_model=MovieOut)
def get_movie(movie_id: int, db: Session = Depends(get_db)):
    row = db.execute(text("SELECT * FROM movies WHERE id = :id"), {"id": movie_id}).fetchone()
    if not row:
        raise HTTPException(status_code=404, detail="Movie not found")
    return row_to_dict(row)


@router.post("/", response_model=MovieOut, status_code=201)
def create_movie(movie: MovieCreate, db: Session = Depends(get_db), _=Depends(require_admin)):
    db.execute(
        text("""
            INSERT INTO movies (title, original_title, overview, tagline, poster_path,
                backdrop_path, banner_url, release_date, runtime, status, language,
                vote_average, vote_count, popularity, imdb_id, imdb_rating, imdb_link,
                budget, revenue, genres, production_companies, production_countries,
                spoken_languages, cast, crew, keywords, trailer_url, adult, is_featured)
            VALUES (:title, :original_title, :overview, :tagline, :poster_path,
                :backdrop_path, :banner_url, :release_date, :runtime, :status, :language,
                :vote_average, :vote_count, :popularity, :imdb_id, :imdb_rating, :imdb_link,
                :budget, :revenue, :genres, :production_companies, :production_countries,
                :spoken_languages, :cast, :crew, :keywords, :trailer_url, :adult, :is_featured)
        """),
        {
            "title": movie.title,
            "original_title": movie.original_title,
            "overview": movie.overview,
            "tagline": movie.tagline,
            "poster_path": movie.poster_path,
            "backdrop_path": movie.backdrop_path,
            "banner_url": movie.banner_url,
            "release_date": str(movie.release_date) if movie.release_date else None,
            "runtime": movie.runtime,
            "status": movie.status,
            "language": movie.language,
            "vote_average": movie.vote_average or 0.0,
            "vote_count": movie.vote_count or 0,
            "popularity": movie.popularity or 0.0,
            "imdb_id": movie.imdb_id,
            "imdb_rating": movie.imdb_rating,
            "imdb_link": movie.imdb_link,
            "budget": movie.budget,
            "revenue": movie.revenue,
            "genres": json.dumps(movie.genres) if movie.genres else None,
            "production_companies": json.dumps(movie.production_companies) if movie.production_companies else None,
            "production_countries": json.dumps(movie.production_countries) if movie.production_countries else None,
            "spoken_languages": json.dumps(movie.spoken_languages) if movie.spoken_languages else None,
            "cast": json.dumps(movie.cast) if movie.cast else None,
            "crew": json.dumps(movie.crew) if movie.crew else None,
            "keywords": json.dumps(movie.keywords) if movie.keywords else None,
            "trailer_url": movie.trailer_url,
            "adult": 1 if movie.adult else 0,
            "is_featured": 1 if movie.is_featured else 0,
        }
    )
    db.commit()
    new_id = db.execute(text("SELECT last_insert_rowid() as id")).fetchone().id
    row = db.execute(text("SELECT * FROM movies WHERE id = :id"), {"id": new_id}).fetchone()
    return row_to_dict(row)


@router.put("/{movie_id}", response_model=MovieOut)
def update_movie(
    movie_id: int, movie: MovieUpdate,
    db: Session = Depends(get_db), _=Depends(require_admin)
):
    existing = db.execute(text("SELECT id FROM movies WHERE id = :id"), {"id": movie_id}).fetchone()
    if not existing:
        raise HTTPException(status_code=404, detail="Movie not found")

    updates = movie.model_dump(exclude_none=True)
    for key in ["genres", "production_companies", "production_countries",
                "spoken_languages", "cast", "crew", "keywords"]:
        if key in updates and isinstance(updates[key], list):
            updates[key] = json.dumps(updates[key])
    if "release_date" in updates and updates["release_date"]:
        updates["release_date"] = str(updates["release_date"])

    set_clause = ", ".join([f"{k} = :{k}" for k in updates])
    updates["movie_id"] = movie_id
    db.execute(text(f"UPDATE movies SET {set_clause} WHERE id = :movie_id"), updates)
    db.commit()
    row = db.execute(text("SELECT * FROM movies WHERE id = :id"), {"id": movie_id}).fetchone()
    return row_to_dict(row)


@router.delete("/{movie_id}")
def delete_movie(movie_id: int, db: Session = Depends(get_db), _=Depends(require_admin)):
    db.execute(text("DELETE FROM movies WHERE id = :id"), {"id": movie_id})
    db.commit()
    return {"message": "Movie deleted"}
