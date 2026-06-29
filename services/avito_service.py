from core.logger import logger
from parser.fake_data import get_fake_listings
from database.repository import add_listing, listing_exists


class AvitoService:

    def start(self):
        listings = get_fake_listings()

        for listing in listings:
            if listing_exists(listing.avito_id):
                logger.info(f"Дубль: {listing.title}")
                continue

            add_listing(listing)
            logger.info(f"Новое объявление сохранено: {listing.title}")