from core.browser import close_browser, get_page
from core.logger import logger
from config.settings import AVITO_URL

class ListingCollector:
    """Сборщик страниц с объявлениями."""

    def collect(self) -> str:
        """Открывает Avito и возвращает текст страницы."""
        playwright, browser, page = get_page(AVITO_URL)

        try:
            title = page.title()
            text = page.locator("body").inner_text()

            logger.info(f"Заголовок страницы: {title}")

            if "Доступ ограничен" in text:
                logger.warning("Avito ограничил доступ")
            else:
                logger.info("Avito доступен")

            return text

        finally:
            close_browser(playwright, browser)