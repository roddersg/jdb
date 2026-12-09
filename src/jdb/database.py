"""Database connection and session management."""

from sqlmodel import create_engine, Session, SQLModel

from .config import DATABASE_URL, DB_DIR


_engine = None


def init_db() -> None:
    """Create the database directory and all tables if they do not exist."""
    DB_DIR.mkdir(parents=True, exist_ok=True)
    engine = create_engine(DATABASE_URL)
    SQLModel.metadata.create_all(engine)


def get_engine():
    """Return a SQLAlchemy engine (created once, cached)."""
    global _engine
    if _engine is None:
        # set echo=True to see SQL statements
        _engine = create_engine(DATABASE_URL, echo=False)
    return _engine


def get_session(engine):
    """Return a SQLModel Session bound to the given engine."""
    return Session(engine)