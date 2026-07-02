from bs4 import BeautifulSoup


class DetailsExtractor:
    """Извлекает детали со страницы объявления."""

    def extract(self, html: str) -> dict:
        soup = BeautifulSoup(html, "html.parser")

        return {
            "seller": None,
            "seller_type": None,
            "published": None,
            "area": None,
            "floor": None,
            "floors": None,
            "rooms": None,
            "image": self._extract_image(soup),
        }

    def _extract_image(self, soup: BeautifulSoup) -> str | None:
        image = soup.select_one('img[itemprop="image"]')

        if not image:
            return None

        return image.get("src")