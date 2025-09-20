from locators.test_locators import Locators
from tests.variables import USER_EMAIL, USER_FIRSTNAME, USER_LASTNAME, USER_PASSWORD

class Actions:
    def __init__(self, page):
        self.locators = Locators(page)

    def register_and_verify_email(self):
        self.locators.register_link.click()
        self.locators.male_radio_btn.check()
        self.locators.reg_firstname.fill(USER_FIRSTNAME)
        self.locators.reg_lastname.fill(USER_LASTNAME)
        self.locators.reg_email.fill(USER_EMAIL)
        self.locators.reg_pass.fill(USER_PASSWORD)
        self.locators.reg_confirm_pass.fill(USER_PASSWORD)
        self.locators.confirm_reg_btn.click()
        header_mail = self.locators.account_email.text_content()
        print("the header email is: "+header_mail)
        assert header_mail == USER_EMAIL

    def add_and_verify_item_in_cart(self):
        self.locators.digital_download_btn.click()
        product_name = self.locators.product_name.text_content()
        self.locators.add_to_cart_btn.click()
        message = self.locators.success_message.text_content()
        assert message == "The product has been added to your shopping cart"
        self.locators.shopping_cart.click()
        product_name_in_cart = self.locators.item_in_shopping_cart.text_content()
        print("the product name in the cart is: "+product_name_in_cart)
        assert product_name_in_cart == product_name





