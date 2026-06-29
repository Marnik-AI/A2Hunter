from playwright.sync_api import sync_playwright


def open_test_page():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.avito.ru", wait_until="domcontentloaded")
        page.wait_for_timeout(3000)

        title = page.title()
        text = page.locator("body").inner_text()

        print("TITLE:", title)

        if "Доступ ограничен" in text:
            print("AVITO_BLOCKED")
        else:
            print("AVITO_OK")

        browser.close()