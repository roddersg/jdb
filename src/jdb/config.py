"""Configuration and constants for the jdb application."""

import sys
from pathlib import Path

# Database location: ~/.jdb/javdb.db
DB_DIR = Path.home() / ".jdb"
DB_PATH = DB_DIR / "javdb.db"
DATABASE_URL = f"sqlite:///{DB_PATH}"

# When True, the missing database directory is created automatically.
# When False, the application exits with an error if DB_PATH is missing.
AUTO_CREATE_DB = True

def ensure_db_exists() -> None:
    """
    Ensure the database location exists.

    If ``DB_PATH`` does not exist:
      * when ``AUTO_CREATE_DB`` is True, create the parent directory so
        SQLite can create the database file on first connection;
      * otherwise, print an error message to stderr and ``sys.exit(1)``.
    """
    if not DB_PATH.exists():
        if AUTO_CREATE_DB:
            DB_DIR.mkdir(parents=True, exist_ok=True)
        else:
            print(
                f"Error: Database not found at {DB_PATH}. "
                "Initialize the database before running the application.",
                file=sys.stderr,
            )
            sys.exit(1)