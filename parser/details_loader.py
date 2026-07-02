from core.browser import close_browser, get_page
from core.logger import logger


class DetailsLoader:
    """Загружает HTML страницы конкретного объявления."""

    def load(self, url: str) -> str:
        playwright, browser, page = get_page(url)

        try:
            html = page.content()
            from pathlib import Path

            Path("samples/details").mkdir(parents=True, exist_ok=True)

            with open(
                    "samples/details/detail_sample.html",
                    "w",
                    encoding="utf-8",
            ) as file:
                file.write(html)

            logger.info(f"Детальная страница загружена: {url}")

            return html

        finally:
            close_browser(playwright, browser)