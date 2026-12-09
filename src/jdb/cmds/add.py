# Reads CSV file and adds records to the database

from sqlmodel import select

from jdb.database import get_engine, get_session, init_db
from jdb.javdb_model import Post
from jdb.config import ensure_db_exists
from jdb.csv_parser import parse_csv

def execute(csv_file: str) -> dict:
    """Parse csv_file, insert non-duplicate rows.
    
    A record is considered duplicate if its 'id' already exists in the database.
    If it does, it is skipped.
    Returns a dictionary indicating the number of records added and skipped, and 
    the last record information (dict with keys 'id', 'page', 'title', 'post_date')
    if any records were added, or None if no records were added.
    """

    # Ensure the DB folder exists and the database is initialized
    ensure_db_exists()
    init_db()

    # parse the CSV file go get the rows
    rows = parse_csv(csv_file)

    # extract the current ids from the database to check for duplicates
    engine = get_engine()
    with get_session(engine) as session:
        statement = select(Post.id)
        existing_ids = set(session.exec(statement).all())

        added = 0
        skipped = 0
        last_record: dict | None = None

        for row in rows:
            if row["id"] in existing_ids:
                skipped += 1
                continue

            # track the last record added
            last_record = row
            session.add(Post(**row))
            existing_ids.add(row["id"])
            added += 1

        session.commit()

    return { 
        "added": added,
        "skipped": skipped,
        "last_record": last_record
            }
