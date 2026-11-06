from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg://postgres:131312@localhost/aurevie"

engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)


def get_connection():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()
