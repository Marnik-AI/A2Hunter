import re

from bs4 import BeautifulSoup

from database.models import Listing
from parser.normalizer import ListingNormalizer


class ListingExtractor:
    """Извлекает объявления из HTML."""

    BASE_URL = "https://www.avito.ru"

    def extract(self, html: str) -> list[Listing]:
        soup = BeautifulSoup(html, "html.parser")
        cards = soup.select('[data-marker="bx-recommendations-block-item"]')

        listings = []

        for card in cards:
            title_tag = card.select_one('[data-marker="title"]')
            price_tag = card.select_one('[data-marker="item-price-value"]')
            location_tag = card.select_one('[data-marker="item-location"]')

            if not title_tag:
                continue

            title = ListingNormalizer.normalize_text(title_tag.get_text())
            price = ListingNormalizer.normalize_text(price_tag.get_text()) if price_tag else "Цена не указана"
            location = ListingNormalizer.normalize_text(location_tag.get_text()) if location_tag else "Локация не указана"

            href = title_tag.get("href", "")
            url = self.BASE_URL + href if href.startswith("/") else href

            avito_id = self._extract_avito_id(url)

            if not avito_id:
                continue

            listings.append(
                Listing(
                    avito_id=avito_id,
                    title=title,
                    price=price,
                    location=location,
                    url=url,
                )
            )

        return listings

    def _extract_avito_id(self, url: str) -> str | None:
        match = re.search(r"_(\d+)", url)
        return match.group(1) if match else None