import sqlite3
from pathlib import Path

DB_PATH = Path("data/a2hunter.db")


def get_connection() -> sqlite3.Connection:
    return sqlite3.connect(DB_PATH)


def init_database() -> None:
    DB_PATH.parent.mkdir(exist_ok=True)

    with get_connection() as connection:
        cursor = connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS listings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                avito_id TEXT UNIQUE,
                title TEXT,
                price TEXT,
                location TEXT,
                url TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

    connection.commit()
    connection.close()