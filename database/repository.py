import sqlite3

from database.database import DB_PATH
from database.models import Listing


def add_listing(listing: Listing):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO listings (
            avito_id,
            title,
            price,
            location,
            url
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        listing.avito_id,
        listing.title,
        listing.price,
        listing.location,
        listing.url
    ))

    connection.commit()
    connection.close()


def listing_exists(avito_id: str) -> bool:
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT 1 FROM listings WHERE avito_id = ?",
        (avito_id,)
    )

    result = cursor.fetchone()

    connection.close()

    return result is not None