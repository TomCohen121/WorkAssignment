from playwright.sync_api import Page, Locator

class Locators:
    def __init__(self, page: Page):
        self.page = page

    @property
    def register_link(self) -> Locator:
        return self.page.get_by_role("link", name="Register")

    @property
    def male_radio_btn(self) -> Locator:
        return self.page.get_by_role("radio", name="Male", exact=True)

    @property
    def reg_firstname(self) -> Locator:
        return self.page.locator("#FirstName")

    @property
    def reg_lastname(self) -> Locator:
        return self.page.locator("#LastName")

    @property
    def reg_email(self) -> Locator:
        return self.page.locator("#Email")

    @property
    def reg_pass(self) -> Locator:
        return self.page.locator("#Password")

    @property
    def reg_confirm_pass(self) -> Locator:
        return self.page.locator("#ConfirmPassword")

    @property
    def account_email(self) -> Locator:
        return self.page.locator("div.header-links ul li:first-child")

    @property
    def confirm_reg_btn(self) -> Locator:
        return self.page.locator("#register-button")

    @property
    def digital_download_btn(self) -> Locator:
        return self.page.get_by_role("link", name="Digital downloads").first

    @property
    def product_name(self) -> Locator:
        return self.page.locator("[data-productid='53'] .product-title a")

    @property
    def add_to_cart_btn(self) -> Locator:
        return self.page.locator("[data-productid='53'] .product-box-add-to-cart-button")

    @property
    def success_message(self) -> Locator:
        return self.page.locator("p.content")

    @property
    def shopping_cart(self) -> Locator:
        return self.page.locator("div.header-links ul li").nth(2)

    @property
    def item_in_shopping_cart(self) -> Locator:
        return self.page.locator(".cart-item-row").nth(0).locator(".product-name")







