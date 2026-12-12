import allure

from data import Urls
from locators.login_page_locators import LoginPageLocators as L
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Войти в аккаунт {email}')
    def login(self, email, password):
        self.open(Urls.LOGIN_PAGE)
        self.type_text(L.EMAIL_INPUT, email)
        self.type_text(L.PASSWORD_INPUT, password)
        self.click(L.LOGIN_BUTTON)
        self.find_visible(MainPageLocators.ORDER_BUTTON)
