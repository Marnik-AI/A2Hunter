from core.logger import logger
from database.models import Listing
from database.repository import add_listing, listing_exists
from parser.collector import ListingCollector
from parser.filter import ListingFilter
from parser.details_loader import DetailsLoader
from parser.details_extractor import DetailsExtractor

class AvitoService:
    """Сервис обработки объявлений Avito."""

    def run(self) -> None:
        """Запускает обработку объявлений."""
        listings = self._load_listings()

        if listings:
            first_listing = listings[0]

            details_loader = DetailsLoader()
            details_extractor = DetailsExtractor()

            details_html = details_loader.load(first_listing.url)
            details = details_extractor.extract(details_html)

            logger.info(f"Детали первого объявления: {details}")

        listing_filter = ListingFilter()

        for listing in listings:
            if listing_filter.is_real_estate(listing):
                self._process_listing(listing)

    def _load_listings(self) -> list[Listing]:
        """Загружает объявления из Avito."""
        collector = ListingCollector()
        return collector.collect()

    def _process_listing(self, listing: Listing) -> None:
        """Обрабатывает одно объявление."""
        if listing_exists(listing.avito_id):
            logger.info(f"Дубль: {listing.title}")
            return

        add_listing(listing)
        logger.info(f"Новое объявление сохранено: {listing.title}")