from core.browser import close_browser, get_page
from core.logger import logger


class DetailsLoader:
    """Загружает HTML страницы конкретного объявления."""

    def load(self, url: str) -> str:
        playwright, browser, page = get_page(url)

        try:
            html = page.content()
            logger.info(f"Детальная страница загружена: {url}")

            return html

        finally:
            close_browser(playwright, browser)