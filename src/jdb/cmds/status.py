# Code to obtain the status of the database.
from sqlmodel import select, func
from typing import Any


from jdb.database import get_engine, get_session
from jdb.javdb_model import Post
from jdb.config import ensure_db_exists

def execute(verbose=False) -> dict[str, Any]:
    """Query the database and return count plus last record."""
    ensure_db_exists()
    engine = get_engine()
    with get_session(engine) as session:
        count = session.exec(select(func.count(Post.id))).one()
        stmt = select(Post).order_by(Post.id.desc()).limit(1)
        result = session.exec(stmt).first()
    return {
        "count": count,
        "last_record": result
    }

