from sqlite3 import Connection

from database.database import get_connection


class BaseRepository:

    @staticmethod
    def get_connection() -> Connection:
        return get_connection()