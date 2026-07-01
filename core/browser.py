from playwright.sync_api import Browser, Page, Playwright, sync_playwright


def get_page(url: str, headless: bool = False) -> tuple[Playwright, Browser, Page]:
    """Открывает страницу через Playwright и возвращает объекты браузера."""
    playwright = sync_playwright().start()
    browser = playwright.chromium.launch(headless=headless)
    page = browser.new_page()

    page.goto(url, wait_until="domcontentloaded")

    return playwright, browser, page


def close_browser(playwright: Playwright, browser: Browser) -> None:
    """Закрывает браузер и останавливает Playwright."""
    browser.close()
    playwright.stop()