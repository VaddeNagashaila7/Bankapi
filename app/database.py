from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ✅ SQLite — can be replaced with PostgreSQL/MySQL later
DATABASE_URL = "sqlite:///./bank.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}  # required only for SQLite
)

SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

Base = declarative_base()


# ✅ Dependency for FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()