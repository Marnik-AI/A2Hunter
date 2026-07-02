import re

from bs4 import BeautifulSoup, Tag
from core.logger import logger
from database.models import Listing
from parser.normalizer import ListingNormalizer


class ListingExtractor:
    """Извлекает объявления из HTML."""

    BASE_URL = "https://www.avito.ru"
    CARD_SELECTOR = '[data-marker="bx-recommendations-block-item"]'

    def extract(self, html: str) -> list[Listing]:
        soup = BeautifulSoup(html, "html.parser")
        cards = soup.select(self.CARD_SELECTOR)

        listings: list[Listing] = []

        for card in cards:
            listing = self._extract_card(card)

            if listing:
                listings.append(listing)
            else:
                logger.debug("Карточка пропущена: не удалось извлечь данные")

        logger.info(f"Найдено карточек в HTML: {len(cards)}")
        logger.info(f"Успешно извлечено объявлений: {len(listings)}")

        return listings

    def _extract_card(self, card: Tag) -> Listing | None:
        title_tag = card.select_one('[data-marker="title"]')
        price_tag = card.select_one('[data-marker="item-price-value"]')
        location_tag = card.select_one('[data-marker="item-location"]')

        if not title_tag:
            return None

        title = self._get_text(title_tag)
        price = self._get_text(price_tag) if price_tag else "Цена не указана"
        location = self._get_text(location_tag) if location_tag else "Локация не указана"

        href = title_tag.get("href", "")
        url = self._build_url(href)

        avito_id = self._extract_avito_id(url)

        if not avito_id:
            return None

        return Listing(
            avito_id=avito_id,
            title=title,
            price=price,
            location=location,
            url=url,
        )

    def _get_text(self, tag: Tag) -> str:
        return ListingNormalizer.normalize_text(tag.get_text())

    def _build_url(self, href: str) -> str:
        return self.BASE_URL + href if href.startswith("/") else href

    def _extract_avito_id(self, url: str) -> str | None:
        match = re.search(r"_(\d+)", url)
        return match.group(1) if match else None