"""Updates the database from a codes_file, indicating downloaded"""

from sqlmodel import select, func
from typing import Any

from jdb.database import get_engine, get_session, init_db
from jdb.javdb_model import Post
from jdb.config import ensure_db_exists

def execute(code_file:str, new_status:int=66) -> list[str]:
    """
    Reads codes from code_file and updates the database uncen field.

    For each code, set the status of the record to status.
    """
    # Read codes (one per line), trim whitespace, dedupe, drop blanks
    with open(code_file, "r", encoding="utf-8") as f:
        # dict handles the dedupe
        codes = {line.strip() for line in f if line.strip()}

    if not codes:
        # no codes found in file
        return []

    # Ensure the DB folder exists and the database is initialized
    ensure_db_exists()
    init_db()

    result = []
    updates: dict[str, int] = {}
    engine = get_engine()
    with get_session(engine) as session:
        # for each code, count matching rows, then update them
        for code in codes:
            # count the number of rows match (so that we can report per-code )
            stmt = select(func.count()).select_from(Post).where(Post.code == code)
            count = session.exec(stmt).one()

            if count == 0:
                updates[code] = 0
                s = f"code={code!r}: Not found."
                result.append(s)
                continue

            # fetch and update matching row, only if status is not the new_status
            stmt = select(Post).where(Post.code == code, Post.uncensored != new_status)
            posts = session.exec(stmt).all()

            for post in posts:
                post.uncensored = new_status
                session.add(post)

            # commit per code so counts reflect this batch
            session.commit()
            updates[code] = len(posts)

            s = f"code={code!r}: {len(posts)} row(s) updated (total matches: {count})"
            result.append(s)

    return result