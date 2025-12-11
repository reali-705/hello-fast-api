"""Módulo de configuração do banco de dados usando SQLAlchemy."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

from hello_fast_api.config import settings


engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False}
    if "sqlite" in settings.DATABASE_URL
    else {},
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Cria uma sessão de banco de dados e a fecha após o uso."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
