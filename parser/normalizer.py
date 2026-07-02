import re


class ListingNormalizer:
    """Нормализует данные объявлений."""

    @staticmethod
    def normalize_price(price: str) -> int:
        numbers = re.sub(r"\D", "", price)

        return int(numbers) if numbers else 0

    @staticmethod
    def normalize_text(text: str) -> str:
        return " ".join(text.split())