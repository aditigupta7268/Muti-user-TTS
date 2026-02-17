from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Updated to use SQLite instead of MySQL
DATABASE_URL = "sqlite:///./tts_db.sqlite3"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # Required for SQLite
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# Adding the missing get_db function
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

