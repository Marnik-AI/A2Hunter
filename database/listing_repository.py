from database.base_repository import BaseRepository
from database.models import Listing


class ListingRepository(BaseRepository):
    """Репозиторий для работы с объявлениями."""

    def add(self, listing: Listing) -> None:
        with self.get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute(
                """
                INSERT OR IGNORE INTO listings (
                    avito_id,
                    title,
                    price,
                    location,
                    url
                )
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    listing.avito_id,
                    listing.title,
                    listing.price,
                    listing.location,
                    listing.url,
                ),
            )

    def exists(self, avito_id: str) -> bool:
        with self.get_connection() as connection:
            cursor = connection.cursor()

            cursor.execute(
                "SELECT 1 FROM listings WHERE avito_id = ?",
                (avito_id,),
            )

            return cursor.fetchone() is not None