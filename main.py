from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes.auth import router as auth_router
from app.routes.user import router as user_router
from app.routes.movie import router as movie_router
from app.routes.review import router as review_router

# Create all tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Movie App API",
    description="""
## Movie App REST API

### Authentication
- Register: `POST /auth/register`
- Login: `POST /auth/login` (OAuth2 form: username + password)
- Get me: `GET /auth/me`

### Roles
- **user** — can browse movies, write reviews
- **admin** — full CRUD on movies and users

### Test Credentials
| Role  | Username     | Password   |
|-------|--------------|------------|
| Admin | admin        | admin123   |
| Admin | superadmin   | super123   |
| User  | rajesh_k     | user123    |
| User  | priya_s      | user123    |
| User  | arun_nair    | user123    |
| User  | sunita_v     | user123    |
| User  | mike_j       | user123    |
    """,
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(movie_router)
app.include_router(review_router)


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Movie App API v2.0",
        "docs": "/docs",
        "redoc": "/redoc",
        "endpoints": {
            "auth": "/auth",
            "users": "/users",
            "movies": "/movies",
            "reviews": "/reviews",
        }
    }


@app.get("/health", tags=["Root"])
def health():
    return {"status": "ok"}
