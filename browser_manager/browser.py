import pytest
from playwright.sync_api import sync_playwright

class Browser:
    def __init__(self, headless=True, slow_mo=2000):  # slow_mo במילישניות (3000 = 3 שניות)
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=headless,
            slow_mo=slow_mo  # הוספת slow motion
        )
        self.context = self.browser.new_context()
        self.page = self.context.new_page()

    def go_to(self, url):
        self.page.goto(url)

    def close(self):
        self.context.close()
        self.browser.close()
        self.playwright.stop()

@pytest.fixture
def browser_fixture():
    b = Browser(headless=False)  # slow_mo=3000 יהיה ברירת המחדל
    yield b
    b.close()