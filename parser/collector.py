from config.settings import AVITO_URL
from core.browser import close_browser, get_page
from core.logger import logger
from parser.html_loader import HtmlLoader


class ListingCollector:
    """Сборщик страниц с объявлениями."""

    def collect(self) -> str:
        """Открывает Avito и возвращает текст страницы."""
        playwright, browser, page = get_page(AVITO_URL)

        try:
            title = page.title()
            text = page.locator("body").inner_text()
            html = page.content()

            loader = HtmlLoader()
            loader.save_text("avito_page.txt", text)
            loader.save_html("avito_page.html", html)

            logger.info(f"Заголовок страницы: {title}")

            if "Доступ ограничен" in text:
                logger.warning("Avito ограничил доступ")
            else:
                logger.info("Avito доступен")

            return text

        finally:
            close_browser(playwright, browser)