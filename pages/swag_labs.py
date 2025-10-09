from selenium.common.exceptions import NoSuchElementException
from pages.base_page import BasePage


class SwagLabs(BasePage):
    def exist_icon(self):
        try:
            self.find_element(locator='div.login_logo')
            return True
        except NoSuchElementException:
            return False

    def exist_username(self):
        try:
            self.find_element(locator='#username')
            return True
        except NoSuchElementException:
            return False

    def exist_password(self):
        try:
            self.find_element(locator='#password')
            return True
        except NoSuchElementException:
            return False




