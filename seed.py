"""
Seed script - run this to populate the database with dummy data.
Usage: python seed.py
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import json
from app.database import engine, Base, SessionLocal
from app.models.user import User
from app.models.movie import Movie
from app.models.review import Review
from app.utils.hash import hash_password
from sqlalchemy import text

# Create tables
Base.metadata.create_all(bind=engine)

db = SessionLocal()

print("Seeding database...")

# ─── USERS ─────────────────────────────────────────────────────────────
users_data = [
    {
        "email": "admin@movieapp.com",
        "username": "admin",
        "password": "admin123",
        "full_name": "Admin User",
        "phone_number": "+91-9876543210",
        "date_of_birth": "1985-06-15",
        "address": "123 Admin Street",
        "city": "Mumbai",
        "country": "India",
        "profile_picture": "https://i.pravatar.cc/150?img=1",
        "role": "admin",
    },
    {
        "email": "superadmin@movieapp.com",
        "username": "superadmin",
        "password": "super123",
        "full_name": "Super Administrator",
        "phone_number": "+91-9876500000",
        "date_of_birth": "1980-01-01",
        "address": "456 Super Admin Lane",
        "city": "Delhi",
        "country": "India",
        "profile_picture": "https://i.pravatar.cc/150?img=2",
        "role": "admin",
    },
    {
        "email": "rajesh.kumar@gmail.com",
        "username": "rajesh_k",
        "password": "user123",
        "full_name": "Rajesh Kumar",
        "phone_number": "+91-9812345678",
        "date_of_birth": "1995-03-22",
        "address": "789 MG Road, Koramangala",
        "city": "Bangalore",
        "country": "India",
        "profile_picture": "https://i.pravatar.cc/150?img=3",
        "role": "user",
    },
    {
        "email": "priya.sharma@gmail.com",
        "username": "priya_s",
        "password": "user123",
        "full_name": "Priya Sharma",
        "phone_number": "+91-9923456789",
        "date_of_birth": "1998-07-14",
        "address": "22 Park Street",
        "city": "Kolkata",
        "country": "India",
        "profile_picture": "https://i.pravatar.cc/150?img=5",
        "role": "user",
    },
    {
        "email": "arun.nair@gmail.com",
        "username": "arun_nair",
        "password": "user123",
        "full_name": "Arun Nair",
        "phone_number": "+91-9034567890",
        "date_of_birth": "1992-11-05",
        "address": "45 Marine Drive",
        "city": "Kochi",
        "country": "India",
        "profile_picture": "https://i.pravatar.cc/150?img=7",
        "role": "user",
    },
    {
        "email": "sunita.verma@gmail.com",
        "username": "sunita_v",
        "password": "user123",
        "full_name": "Sunita Verma",
        "phone_number": "+91-9145678901",
        "date_of_birth": "1990-09-30",
        "address": "12 Civil Lines",
        "city": "Jaipur",
        "country": "India",
        "profile_picture": "https://i.pravatar.cc/150?img=9",
        "role": "user",
    },
    {
        "email": "mike.johnson@gmail.com",
        "username": "mike_j",
        "password": "user123",
        "full_name": "Mike Johnson",
        "phone_number": "+1-555-234-5678",
        "date_of_birth": "1988-04-18",
        "address": "100 Hollywood Blvd",
        "city": "Los Angeles",
        "country": "USA",
        "profile_picture": "https://i.pravatar.cc/150?img=11",
        "role": "user",
    },
]

user_ids = {}
for u in users_data:
    existing = db.execute(text("SELECT id FROM users WHERE username = :un"), {"un": u["username"]}).fetchone()
    if not existing:
        db.execute(
            text("""
                INSERT INTO users (email, username, hashed_password, full_name, phone_number,
                    date_of_birth, address, city, country, profile_picture, role, is_active)
                VALUES (:email, :username, :hashed_password, :full_name, :phone_number,
                    :date_of_birth, :address, :city, :country, :profile_picture, :role, 1)
            """),
            {**u, "hashed_password": hash_password(u.pop("password"))}
        )
        db.commit()
    row = db.execute(text("SELECT id FROM users WHERE username = :un"), {"un": u["username"]}).fetchone()
    user_ids[u["username"]] = row.id
    print(f"  User: {u['username']} ({'admin' if u.get('role')=='admin' else 'user'})")

# ─── MOVIES ─────────────────────────────────────────────────────────────
movies_data = [
    {
        "title": "Avengers: Endgame",
        "original_title": "Avengers: Endgame",
        "overview": "After the devastating events of Avengers: Infinity War, the universe is in ruins. With the help of remaining allies, the Avengers assemble once more in order to reverse Thanos' actions and restore balance to the universe.",
        "tagline": "Part of the journey is the end.",
        "poster_path": "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/7RyHsO4yDXtBv1zUU3mTpHeQ0d5.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/7RyHsO4yDXtBv1zUU3mTpHeQ0d5.jpg",
        "release_date": "2019-04-26",
        "runtime": 181,
        "status": "Released",
        "language": "en",
        "vote_average": 8.4,
        "vote_count": 24000,
        "popularity": 98.5,
        "imdb_id": "tt4154796",
        "imdb_rating": 8.4,
        "imdb_link": "https://www.imdb.com/title/tt4154796/",
        "budget": 356000000,
        "revenue": 2797800564,
        "genres": ["Action", "Adventure", "Science Fiction"],
        "cast": [
            {"name": "Robert Downey Jr.", "character": "Tony Stark / Iron Man", "profile_path": "https://image.tmdb.org/t/p/w185/5qHNjhtjMD4YWH3UP0rm4tKwxCL.jpg"},
            {"name": "Chris Evans", "character": "Steve Rogers / Captain America", "profile_path": "https://image.tmdb.org/t/p/w185/3bOGNsHlrswhyW79uvIHH1V43JI.jpg"},
            {"name": "Scarlett Johansson", "character": "Natasha Romanoff", "profile_path": "https://image.tmdb.org/t/p/w185/6NsMbJXRlDZuDzatN2akFdGuTvx.jpg"},
        ],
        "crew": [{"name": "Anthony Russo", "job": "Director"}, {"name": "Joe Russo", "job": "Director"}],
        "keywords": ["superhero", "marvel", "avengers", "thanos", "time travel"],
        "trailer_url": "https://www.youtube.com/watch?v=TcMBFSGVi1c",
        "is_featured": True,
    },
    {
        "title": "Inception",
        "original_title": "Inception",
        "overview": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O., but his tragic past may doom the project and his team to disaster.",
        "tagline": "Your mind is the scene of the crime.",
        "poster_path": "https://image.tmdb.org/t/p/w500/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/s3TBrRGB1iav7gFOCNx3H31MoES.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/s3TBrRGB1iav7gFOCNx3H31MoES.jpg",
        "release_date": "2010-07-16",
        "runtime": 148,
        "status": "Released",
        "language": "en",
        "vote_average": 8.4,
        "vote_count": 35000,
        "popularity": 85.3,
        "imdb_id": "tt1375666",
        "imdb_rating": 8.8,
        "imdb_link": "https://www.imdb.com/title/tt1375666/",
        "budget": 160000000,
        "revenue": 836800000,
        "genres": ["Action", "Science Fiction", "Adventure"],
        "cast": [
            {"name": "Leonardo DiCaprio", "character": "Dom Cobb", "profile_path": "https://image.tmdb.org/t/p/w185/wo2hJpn04vbtmh0B9utCFdsQhxM.jpg"},
            {"name": "Joseph Gordon-Levitt", "character": "Arthur", "profile_path": "https://image.tmdb.org/t/p/w185/zSuXCR6xCKIgo9gQg9uC0aNdAoa.jpg"},
        ],
        "crew": [{"name": "Christopher Nolan", "job": "Director"}],
        "keywords": ["dream", "heist", "subconscious", "thriller"],
        "trailer_url": "https://www.youtube.com/watch?v=YoHD9XEInc0",
        "is_featured": True,
    },
    {
        "title": "The Dark Knight",
        "original_title": "The Dark Knight",
        "overview": "Batman raises the stakes in his war on crime. With the help of Lt. Jim Gordon and District Attorney Harvey Dent, Batman sets out to dismantle the remaining criminal organizations that plague the streets. The partnership proves to be effective, but they soon find themselves prey to a reign of chaos unleashed by a rising criminal mastermind known to the terrified citizens of Gotham as the Joker.",
        "tagline": "Why so serious?",
        "poster_path": "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/hqkIcbrOHL86UncnHIsHVcVmzue.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/hqkIcbrOHL86UncnHIsHVcVmzue.jpg",
        "release_date": "2008-07-18",
        "runtime": 152,
        "status": "Released",
        "language": "en",
        "vote_average": 8.5,
        "vote_count": 32000,
        "popularity": 92.1,
        "imdb_id": "tt0468569",
        "imdb_rating": 9.0,
        "imdb_link": "https://www.imdb.com/title/tt0468569/",
        "budget": 185000000,
        "revenue": 1004558444,
        "genres": ["Drama", "Action", "Crime", "Thriller"],
        "cast": [
            {"name": "Christian Bale", "character": "Bruce Wayne / Batman", "profile_path": "https://image.tmdb.org/t/p/w185/qCpZn2e3dimwbryLnqxZuI88PTi.jpg"},
            {"name": "Heath Ledger", "character": "Joker", "profile_path": "https://image.tmdb.org/t/p/w185/5Y9HnYYa9jF4NunY9lSgJGjSe8E.jpg"},
        ],
        "crew": [{"name": "Christopher Nolan", "job": "Director"}],
        "keywords": ["batman", "joker", "gotham", "vigilante"],
        "trailer_url": "https://www.youtube.com/watch?v=EXeTwQWrcwY",
        "is_featured": True,
    },
    {
        "title": "Interstellar",
        "original_title": "Interstellar",
        "overview": "The adventures of a group of explorers who make use of a newly discovered wormhole to surpass the limitations on human space travel and conquer the vast distances involved in an interstellar voyage.",
        "tagline": "Mankind was born on Earth. It was never meant to die here.",
        "poster_path": "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/xu9zaAevzQ5nnrsXN6JnDDsoqkj.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/xu9zaAevzQ5nnrsXN6JnDDsoqkj.jpg",
        "release_date": "2014-11-07",
        "runtime": 169,
        "status": "Released",
        "language": "en",
        "vote_average": 8.4,
        "vote_count": 33000,
        "popularity": 89.7,
        "imdb_id": "tt0816692",
        "imdb_rating": 8.7,
        "imdb_link": "https://www.imdb.com/title/tt0816692/",
        "budget": 165000000,
        "revenue": 701729206,
        "genres": ["Adventure", "Drama", "Science Fiction"],
        "cast": [
            {"name": "Matthew McConaughey", "character": "Cooper", "profile_path": "https://image.tmdb.org/t/p/w185/wJiGedOCZhwMx9DezY8uwbNxmAY.jpg"},
            {"name": "Anne Hathaway", "character": "Brand", "profile_path": "https://image.tmdb.org/t/p/w185/tLelKoPNiyJCSEfjC5lkOMgFR7Q.jpg"},
        ],
        "crew": [{"name": "Christopher Nolan", "job": "Director"}],
        "keywords": ["space", "wormhole", "time", "gravity", "future"],
        "trailer_url": "https://www.youtube.com/watch?v=zSWdZVtXT7E",
        "is_featured": True,
    },
    {
        "title": "Parasite",
        "original_title": "기생충",
        "overview": "All unemployed, Ki-taek's family takes a peculiar interest in the wealthy and glamorous Park family. After his son Ki-woo is recommended for a well-paying tutoring job, leading to all of them infiltrating and parasitizing the Park household, a savage, underhanded battle for dominance breaks out.",
        "tagline": "Act like you own the place.",
        "poster_path": "https://image.tmdb.org/t/p/w500/7IiTTgloJzvGI1TAYymCfbfl3vT.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/ApiBzeaa95TNYliSbQ8pJv4Fje7.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/ApiBzeaa95TNYliSbQ8pJv4Fje7.jpg",
        "release_date": "2019-11-08",
        "runtime": 132,
        "status": "Released",
        "language": "ko",
        "vote_average": 8.5,
        "vote_count": 17000,
        "popularity": 75.2,
        "imdb_id": "tt6751668",
        "imdb_rating": 8.5,
        "imdb_link": "https://www.imdb.com/title/tt6751668/",
        "budget": 11400000,
        "revenue": 258773645,
        "genres": ["Comedy", "Thriller", "Drama"],
        "cast": [
            {"name": "Song Kang-ho", "character": "Ki-taek", "profile_path": "https://image.tmdb.org/t/p/w185/1c6ZWj5VdZfHdNXoQIkm2mfVj6a.jpg"},
        ],
        "crew": [{"name": "Bong Joon-ho", "job": "Director"}],
        "keywords": ["class", "social", "family", "satire", "korean"],
        "trailer_url": "https://www.youtube.com/watch?v=5xH0HfJHsaY",
        "is_featured": False,
    },
    {
        "title": "Dune: Part Two",
        "original_title": "Dune: Part Two",
        "overview": "Follow the mythic journey of Paul Atreides as he unites with Chani and the Fremen while on a path of revenge against the conspirators who destroyed his family. Facing a choice between the love of his life and the fate of the known universe, he endeavors to prevent a terrible future only he can foresee.",
        "tagline": "Long live the fighters.",
        "poster_path": "https://image.tmdb.org/t/p/w500/1pdfLvkbY9ohJlCjQH2CZjjYVvJ.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/xOMo8BRK7PfcJv9JCnx7s5hj0PX.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/xOMo8BRK7PfcJv9JCnx7s5hj0PX.jpg",
        "release_date": "2024-03-01",
        "runtime": 166,
        "status": "Released",
        "language": "en",
        "vote_average": 8.3,
        "vote_count": 7500,
        "popularity": 95.8,
        "imdb_id": "tt15239678",
        "imdb_rating": 8.5,
        "imdb_link": "https://www.imdb.com/title/tt15239678/",
        "budget": 190000000,
        "revenue": 711800000,
        "genres": ["Science Fiction", "Adventure", "Action"],
        "cast": [
            {"name": "Timothée Chalamet", "character": "Paul Atreides", "profile_path": "https://image.tmdb.org/t/p/w185/BE2sdjpgsa2rNTFa66f7upkaOP.jpg"},
            {"name": "Zendaya", "character": "Chani", "profile_path": "https://image.tmdb.org/t/p/w185/6TE2AlOUqcrs7CyJiWYgodmee1r.jpg"},
        ],
        "crew": [{"name": "Denis Villeneuve", "job": "Director"}],
        "keywords": ["dune", "desert", "fremen", "spice", "sci-fi"],
        "trailer_url": "https://www.youtube.com/watch?v=Way9Dexny3w",
        "is_featured": True,
    },
    {
        "title": "Oppenheimer",
        "original_title": "Oppenheimer",
        "overview": "The story of J. Robert Oppenheimer's role in the development of the atomic bomb during World War II.",
        "tagline": "The world forever changes.",
        "poster_path": "https://image.tmdb.org/t/p/w500/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/rLb2cwF3Pazuxaj0sRXQ037tGI1.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/rLb2cwF3Pazuxaj0sRXQ037tGI1.jpg",
        "release_date": "2023-07-21",
        "runtime": 180,
        "status": "Released",
        "language": "en",
        "vote_average": 8.2,
        "vote_count": 9500,
        "popularity": 88.0,
        "imdb_id": "tt15398776",
        "imdb_rating": 8.3,
        "imdb_link": "https://www.imdb.com/title/tt15398776/",
        "budget": 100000000,
        "revenue": 952000000,
        "genres": ["Drama", "History", "Thriller"],
        "cast": [
            {"name": "Cillian Murphy", "character": "J. Robert Oppenheimer", "profile_path": "https://image.tmdb.org/t/p/w185/dm6V24NjjvjMiCtbMkc8Y2WPm2e.jpg"},
            {"name": "Emily Blunt", "character": "Kitty Oppenheimer", "profile_path": "https://image.tmdb.org/t/p/w185/5yMh4Ir8BWTR7OrqW7Dbp5YAQKu.jpg"},
        ],
        "crew": [{"name": "Christopher Nolan", "job": "Director"}],
        "keywords": ["atomic bomb", "nuclear", "history", "WWII", "physicist"],
        "trailer_url": "https://www.youtube.com/watch?v=uYPbbksJxIg",
        "is_featured": True,
    },
    {
        "title": "Spider-Man: Across the Spider-Verse",
        "original_title": "Spider-Man: Across the Spider-Verse",
        "overview": "After reuniting with Gwen Stacy, Brooklyn's full-time, friendly neighborhood Spider-Man is catapulted across the Multiverse, where he encounters a team of Spider-People charged with protecting its very existence.",
        "tagline": "It's how you wear the mask that matters.",
        "poster_path": "https://image.tmdb.org/t/p/w500/8Vt6mWEReuy4Of61Lnj5Xj704m8.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/4HodYYKEIsGOdinkGi2Ucz6X9i0.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/4HodYYKEIsGOdinkGi2Ucz6X9i0.jpg",
        "release_date": "2023-06-02",
        "runtime": 140,
        "status": "Released",
        "language": "en",
        "vote_average": 8.7,
        "vote_count": 8200,
        "popularity": 79.4,
        "imdb_id": "tt9362722",
        "imdb_rating": 8.6,
        "imdb_link": "https://www.imdb.com/title/tt9362722/",
        "budget": 100000000,
        "revenue": 690000000,
        "genres": ["Animation", "Action", "Adventure", "Science Fiction"],
        "cast": [
            {"name": "Shameik Moore", "character": "Miles Morales / Spider-Man", "profile_path": ""},
            {"name": "Hailee Steinfeld", "character": "Gwen Stacy / Spider-Woman", "profile_path": ""},
        ],
        "crew": [{"name": "Joaquim Dos Santos", "job": "Director"}, {"name": "Kemp Powers", "job": "Director"}],
        "keywords": ["spider-man", "multiverse", "animation", "marvel"],
        "trailer_url": "https://www.youtube.com/watch?v=cqGjhVJWtEg",
        "is_featured": True,
    },
    {
        "title": "The Shawshank Redemption",
        "original_title": "The Shawshank Redemption",
        "overview": "Framed in the 1940s for the double murder of his wife and her lover, upstanding banker Andy Dufresne begins a new life at the Shawshank State Penitentiary, where he puts his accounting skills to work for an amoral warden.",
        "tagline": "Fear can hold you prisoner. Hope can set you free.",
        "poster_path": "https://image.tmdb.org/t/p/w500/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/kXfqcdQKsToO0OUXHcrrNCHDBzO.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/kXfqcdQKsToO0OUXHcrrNCHDBzO.jpg",
        "release_date": "1994-09-23",
        "runtime": 142,
        "status": "Released",
        "language": "en",
        "vote_average": 8.7,
        "vote_count": 26000,
        "popularity": 72.5,
        "imdb_id": "tt0111161",
        "imdb_rating": 9.3,
        "imdb_link": "https://www.imdb.com/title/tt0111161/",
        "budget": 25000000,
        "revenue": 58300000,
        "genres": ["Drama", "Crime"],
        "cast": [
            {"name": "Tim Robbins", "character": "Andy Dufresne", "profile_path": "https://image.tmdb.org/t/p/w185/xIh2OSdHgLROtlKKkrLWqGFbZAZ.jpg"},
            {"name": "Morgan Freeman", "character": "Ellis Boyd 'Red' Redding", "profile_path": "https://image.tmdb.org/t/p/w185/oIciQWr8VwKoR8TmAw1owaiZFyb.jpg"},
        ],
        "crew": [{"name": "Frank Darabont", "job": "Director"}],
        "keywords": ["prison", "redemption", "hope", "friendship"],
        "trailer_url": "https://www.youtube.com/watch?v=6hB3S9bIaco",
        "is_featured": False,
    },
    {
        "title": "RRR",
        "original_title": "RRR - రౌద్రం రణం రుధిరం",
        "overview": "A fearless revolutionary and an officer in the British force, who once shared a deep bond, decide to join hands and chart the course of large-scale revolution against British rule in 1920s India.",
        "tagline": "Rise. Roar. Revolt.",
        "poster_path": "https://image.tmdb.org/t/p/w500/nEufeZa1ZM7UC1Oh65BnQAaTlMW.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/a6TgGkr2u9cXXlCTLIJZiABRYRs.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/a6TgGkr2u9cXXlCTLIJZiABRYRs.jpg",
        "release_date": "2022-03-25",
        "runtime": 187,
        "status": "Released",
        "language": "te",
        "vote_average": 7.9,
        "vote_count": 4500,
        "popularity": 68.3,
        "imdb_id": "tt8178634",
        "imdb_rating": 7.9,
        "imdb_link": "https://www.imdb.com/title/tt8178634/",
        "budget": 72000000,
        "revenue": 215000000,
        "genres": ["Action", "Drama", "History"],
        "cast": [
            {"name": "N. T. Rama Rao Jr.", "character": "Komaram Bheem", "profile_path": ""},
            {"name": "Ram Charan", "character": "Alluri Sitarama Raju", "profile_path": ""},
        ],
        "crew": [{"name": "S. S. Rajamouli", "job": "Director"}],
        "keywords": ["telugu", "india", "british", "revolution", "period"],
        "trailer_url": "https://www.youtube.com/watch?v=f_vbAtFSEc0",
        "is_featured": False,
    },
    {
        "title": "Kalki 2898-AD",
        "original_title": "Kalki 2898-AD",
        "overview": "In a distant future, a fierce warrior and a devoted protector become embroiled in events that could bring a prophecy about the birth of Kalki, the final avatar of Vishnu, to fruition.",
        "tagline": "The Future of India",
        "poster_path": "https://image.tmdb.org/t/p/w500/4oFsOjr1bw3qYEk6nbMeOL0U3fR.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/5gfuRuJHOWlQ0hxQTh3ZBRJ48Z4.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/5gfuRuJHOWlQ0hxQTh3ZBRJ48Z4.jpg",
        "release_date": "2024-06-27",
        "runtime": 181,
        "status": "Released",
        "language": "te",
        "vote_average": 7.5,
        "vote_count": 2800,
        "popularity": 60.1,
        "imdb_id": "tt12735846",
        "imdb_rating": 7.3,
        "imdb_link": "https://www.imdb.com/title/tt12735846/",
        "budget": 75000000,
        "revenue": 150000000,
        "genres": ["Action", "Science Fiction", "Mythology"],
        "cast": [
            {"name": "Prabhas", "character": "Bhairava", "profile_path": ""},
            {"name": "Deepika Padukone", "character": "SUM-80", "profile_path": ""},
            {"name": "Amitabh Bachchan", "character": "Ashwatthama", "profile_path": ""},
        ],
        "crew": [{"name": "Nag Ashwin", "job": "Director"}],
        "keywords": ["kalki", "mythology", "futuristic", "vishnu", "indian"],
        "trailer_url": "https://www.youtube.com/watch?v=Gv5gBo-pS0k",
        "is_featured": True,
    },
    {
        "title": "Deadpool & Wolverine",
        "original_title": "Deadpool & Wolverine",
        "overview": "A listless Wade Wilson toils away in civilian life with his days as the morally flexible mercenary, Deadpool, behind him. But when his homeworld faces an existential threat, Wade must reluctantly suit-up again with an even more reluctant Wolverine.",
        "tagline": "You can't spell team without ME.",
        "poster_path": "https://image.tmdb.org/t/p/w500/8cdWjvZQUExUUTzyp4t6EDMubfO.jpg",
        "backdrop_path": "https://image.tmdb.org/t/p/w1280/4mcr0MkBerZkLaEeAKSaEfSdVvf.jpg",
        "banner_url": "https://image.tmdb.org/t/p/original/4mcr0MkBerZkLaEeAKSaEfSdVvf.jpg",
        "release_date": "2024-07-26",
        "runtime": 128,
        "status": "Released",
        "language": "en",
        "vote_average": 7.8,
        "vote_count": 5600,
        "popularity": 82.3,
        "imdb_id": "tt6263850",
        "imdb_rating": 7.7,
        "imdb_link": "https://www.imdb.com/title/tt6263850/",
        "budget": 200000000,
        "revenue": 1338000000,
        "genres": ["Action", "Comedy", "Science Fiction"],
        "cast": [
            {"name": "Ryan Reynolds", "character": "Wade Wilson / Deadpool", "profile_path": ""},
            {"name": "Hugh Jackman", "character": "Logan / Wolverine", "profile_path": ""},
        ],
        "crew": [{"name": "Shawn Levy", "job": "Director"}],
        "keywords": ["deadpool", "wolverine", "marvel", "multiverse", "comedy"],
        "trailer_url": "https://www.youtube.com/watch?v=73_1biulkYk",
        "is_featured": True,
    },
]

movie_ids = []
for m in movies_data:
    existing = db.execute(text("SELECT id FROM movies WHERE title = :t"), {"t": m["title"]}).fetchone()
    if not existing:
        db.execute(
            text("""
                INSERT INTO movies (title, original_title, overview, tagline, poster_path, backdrop_path,
                    banner_url, release_date, runtime, status, language, vote_average, vote_count,
                    popularity, imdb_id, imdb_rating, imdb_link, budget, revenue, genres,
                    production_companies, production_countries, spoken_languages, cast, crew,
                    keywords, trailer_url, adult, is_featured)
                VALUES (:title, :original_title, :overview, :tagline, :poster_path, :backdrop_path,
                    :banner_url, :release_date, :runtime, :status, :language, :vote_average, :vote_count,
                    :popularity, :imdb_id, :imdb_rating, :imdb_link, :budget, :revenue, :genres,
                    NULL, NULL, NULL, :cast, :crew,
                    :keywords, :trailer_url, 0, :is_featured)
            """),
            {
                **{k: v for k, v in m.items() if k not in ["genres", "cast", "crew", "keywords"]},
                "genres": json.dumps(m.get("genres", [])),
                "cast": json.dumps(m.get("cast", [])),
                "crew": json.dumps(m.get("crew", [])),
                "keywords": json.dumps(m.get("keywords", [])),
                "is_featured": 1 if m.get("is_featured") else 0,
            }
        )
        db.commit()
    row = db.execute(text("SELECT id FROM movies WHERE title = :t"), {"t": m["title"]}).fetchone()
    movie_ids.append(row.id)
    print(f"  Movie: {m['title']}")

# ─── REVIEWS ─────────────────────────────────────────────────────────────
reviews_data = [
    {"movie": "Avengers: Endgame", "username": "rajesh_k", "rating": 9.5, "content": "Absolutely epic conclusion to the Infinity Saga! Every scene was perfectly crafted."},
    {"movie": "Avengers: Endgame", "username": "priya_s", "rating": 8.0, "content": "Great movie but a bit too long. The final battle was incredible though!"},
    {"movie": "Inception", "username": "rajesh_k", "rating": 10.0, "content": "Mind-blowing masterpiece. Nolan at his finest. Watch it multiple times!"},
    {"movie": "Inception", "username": "arun_nair", "rating": 9.0, "content": "Complex but rewarding. The score by Hans Zimmer is unforgettable."},
    {"movie": "The Dark Knight", "username": "mike_j", "rating": 10.0, "content": "Heath Ledger's Joker is one of the greatest performances in cinema history."},
    {"movie": "The Dark Knight", "username": "sunita_v", "rating": 9.5, "content": "Perfect superhero film. Dark, gritty, and brilliant."},
    {"movie": "Interstellar", "username": "priya_s", "rating": 9.0, "content": "Stunning visuals and emotional depth. Cried at the bookcase scene."},
    {"movie": "Parasite", "username": "arun_nair", "rating": 9.5, "content": "Bong Joon-ho is a genius. Social commentary wrapped in perfect filmmaking."},
    {"movie": "Dune: Part Two", "username": "mike_j", "rating": 9.0, "content": "Epic sci-fi filmmaking at its peak. Zendaya was fantastic."},
    {"movie": "Oppenheimer", "username": "sunita_v", "rating": 8.5, "content": "Heavy and important film. Cillian Murphy deserved every award."},
    {"movie": "RRR", "username": "rajesh_k", "rating": 9.0, "content": "Rajamouli outdid himself. Naatu Naatu was an absolute banger!"},
    {"movie": "Kalki 2898-AD", "username": "priya_s", "rating": 7.5, "content": "Ambitious and visually stunning. Prabhas was great in the role."},
]

for r in reviews_data:
    movie_row = db.execute(text("SELECT id FROM movies WHERE title = :t"), {"t": r["movie"]}).fetchone()
    user_row = db.execute(text("SELECT id FROM users WHERE username = :u"), {"u": r["username"]}).fetchone()
    if movie_row and user_row:
        existing = db.execute(
            text("SELECT id FROM reviews WHERE movie_id = :m AND user_id = :u"),
            {"m": movie_row.id, "u": user_row.id}
        ).fetchone()
        if not existing:
            db.execute(
                text("INSERT INTO reviews (movie_id, user_id, rating, content) VALUES (:m, :u, :r, :c)"),
                {"m": movie_row.id, "u": user_row.id, "r": r["rating"], "c": r["content"]}
            )
            db.commit()
            print(f"  Review: {r['username']} -> {r['movie']}")

db.close()
print("\n✅ Seeding complete!")
print("\n📋 Test Credentials:")
print("  Admin:     username=admin        password=admin123")
print("  Admin 2:   username=superadmin   password=super123")
print("  User 1:    username=rajesh_k     password=user123")
print("  User 2:    username=priya_s      password=user123")
print("  User 3:    username=arun_nair    password=user123")
print("  User 4:    username=sunita_v     password=user123")
print("  User 5:    username=mike_j       password=user123")
