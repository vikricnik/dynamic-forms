from collections.abc import Generator
from typing import Annotated

from fastapi import Depends
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker
from sqlalchemy.pool import StaticPool  # noqa: F401

DATABASE_URL = "sqlite:///./app.db"
# connect_args is only needed for SQLite
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# DATABASE_URL = "sqlite://"
# # StaticPool is required so all requests share the same in-memory database
# engine = create_engine(
#     DATABASE_URL,
#     connect_args={"check_same_thread": False},
#     poolclass=StaticPool,
# )

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db() -> Generator[Session]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Reusable type-safe dependency alias for your routes
DbSession = Annotated[Session, Depends(get_db)]
