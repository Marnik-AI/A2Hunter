from config.settings import AVITO_SEARCH_URL
from core.browser import close_browser, get_page
from core.logger import logger
from parser.html_loader import HtmlLoader
from parser.extractor import ListingExtractor

class ListingCollector:
    """Сборщик страниц с объявлениями."""

    def collect(self):
        """Открывает Avito и возвращает текст страницы."""
        playwright, browser, page = get_page(AVITO_SEARCH_URL)

        try:
            title = page.title()
            text = page.locator("body").inner_text()
            logger.info(f"Размер текста: {len(text)} символов")
            html = page.content()
            logger.info(f"Размер HTML: {len(html)} символов")
            extractor = ListingExtractor()
            listings = extractor.extract(html)

            logger.info(f"Извлечено объявлений: {len(listings)}")

            loader = HtmlLoader()
            loader.save_text("avito_page.txt", text)
            html_path = loader.save_html("avito_page.html", html)
            loader.copy_to_samples(html_path, "avito_page_sample.html")

            logger.info(f"Заголовок страницы: {title}")

            if "Доступ ограничен" in text:
                logger.warning("Avito ограничил доступ")
            else:
                logger.info("Avito доступен")

            return listings

        finally:
            close_browser(playwright, browser)