import allure

from data import ORDER_NUMBER_PLACEHOLDER, Urls
from locators.main_page_locators import MainPageLocators as L
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Открыть главную страницу (конструктор)')
    def open_main(self):
        self.open(Urls.BASE_URL)
        self.find_visible(L.TITLE)

    @allure.step('Проверить, что открыт конструктор')
    def is_opened(self):
        self.wait_url(Urls.BASE_URL)
        return self.is_visible(L.TITLE)

    @allure.step('Получить название ингредиента')
    def get_ingredient_name(self, ingredient_locator):
        return self.find_visible(ingredient_locator).find_element(*L.INGREDIENT_NAME).text

    @allure.step('Получить значение счётчика ингредиента')
    def get_ingredient_counter(self, ingredient_locator):
        counter = self.find_visible(ingredient_locator).find_element(*L.INGREDIENT_COUNTER)
        return int(counter.text)

    @allure.step('Кликнуть на ингредиент')
    def click_ingredient(self, ingredient_locator):
        self.click(ingredient_locator)

    @allure.step('Проверить, что открыто окно с деталями ингредиента')
    def is_ingredient_details_opened(self):
        return self.is_visible(L.INGREDIENT_DETAILS_TITLE)

    @allure.step('Получить название ингредиента в окне деталей')
    def get_ingredient_details_name(self):
        return self.get_text(L.INGREDIENT_DETAILS_NAME)

    @allure.step('Закрыть модальное окно крестиком')
    def close_modal(self):
        self.click(L.MODAL_CLOSE_BUTTON)

    @allure.step('Проверить, что модальное окно закрыто')
    def is_modal_closed(self):
        return self.is_invisible(L.OPENED_MODAL)

    @allure.step('Перетащить ингредиент в конструктор')
    def add_ingredient_to_order(self, ingredient_locator):
        self.drag_and_drop(ingredient_locator, L.CONSTRUCTOR_BASKET)

    @allure.step('Дождаться, что счётчик ингредиента станет {expected}')
    def wait_ingredient_counter(self, ingredient_locator, expected):
        self.wait().until(lambda driver: int(
            driver.find_element(*ingredient_locator).find_element(*L.INGREDIENT_COUNTER).text) == expected)
        return self.get_ingredient_counter(ingredient_locator)

    @allure.step('Оформить заказ и получить его номер')
    def make_order(self):
        self.add_ingredient_to_order(L.BUN)
        self.add_ingredient_to_order(L.SAUCE)
        self.click(L.ORDER_BUTTON)
        self.wait().until(lambda driver: driver.find_element(*L.ORDER_NUMBER).text
                          not in ('', ORDER_NUMBER_PLACEHOLDER))
        number = self.get_text(L.ORDER_NUMBER)
        self.close_modal()
        self.is_modal_closed()
        return number
