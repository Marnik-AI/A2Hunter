from core.logger import logger
from database.models import Listing
from database.repository import add_listing, listing_exists
from data.fake_data import get_fake_listings
from parser.collector import ListingCollector


class AvitoService:
    """Сервис обработки объявлений Avito."""

    def run(self) -> None:
        """Запускает обработку объявлений."""
        self._check_source_availability()

        listings = self._load_listings()

        for listing in listings:
            self._process_listing(listing)

    def _check_source_availability(self) -> None:
        """Проверяет доступность источника данных."""
        collector = ListingCollector()
        collector.collect()

    def _load_listings(self) -> list[Listing]:
        """Загружает тестовые объявления."""
        return get_fake_listings()

    def _process_listing(self, listing: Listing) -> None:
        """Обрабатывает одно объявление."""
        if listing_exists(listing.avito_id):
            logger.info(f"Дубль: {listing.title}")
            return

        add_listing(listing)
        logger.info(f"Новое объявление сохранено: {listing.title}")