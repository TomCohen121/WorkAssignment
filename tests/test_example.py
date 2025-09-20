from browser_manager.browser import browser_fixture
from locators.test_locators import Locators
from workflows.test_actions import Actions
from tests.variables import USER_EMAIL,BASE_URL


def test_search(browser_fixture):
    browser_fixture.go_to(BASE_URL)
    action = Actions(browser_fixture.page)
    locators = Locators(browser_fixture.page)

    action.register_and_verify_email()
    action.add_and_verify_item_in_cart()


