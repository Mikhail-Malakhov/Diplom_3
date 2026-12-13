import allure

from data import ORDER_DONE_TIMEOUT, Urls
from locators.feed_page_locators import FeedPageLocators as L
from pages.base_page import BasePage


class FeedPage(BasePage):

    @allure.step('Открыть «Ленту заказов»')
    def open_feed(self):
        self.open(Urls.FEED_PAGE)
        self.find_visible(L.TITLE)

    @allure.step('Проверить, что открыта «Лента заказов»')
    def is_opened(self):
        self.wait_url(Urls.FEED_PAGE)
        return self.is_visible(L.TITLE)

    @allure.step('Получить счётчик «Выполнено за всё время»')
    def get_total_done(self):
        return int(self.get_text(L.TOTAL_DONE))

    @allure.step('Получить счётчик «Выполнено за сегодня»')
    def get_today_done(self):
        return int(self.get_text(L.TODAY_DONE))

    @allure.step('Дождаться, что «Выполнено за всё время» станет больше {previous}')
    def wait_total_done_greater_than(self, previous):
        self.wait(ORDER_DONE_TIMEOUT).until(
            lambda driver: int(driver.find_element(*L.TOTAL_DONE).text) > previous)
        return self.get_total_done()

    @allure.step('Дождаться, что «Выполнено за сегодня» станет больше {previous}')
    def wait_today_done_greater_than(self, previous):
        self.wait(ORDER_DONE_TIMEOUT).until(
            lambda driver: int(driver.find_element(*L.TODAY_DONE).text) > previous)
        return self.get_today_done()

    @allure.step('Получить номера заказов в разделе «В работе»')
    def get_in_progress_numbers(self):
        items = self.driver.find_elements(*L.IN_PROGRESS_ORDERS)
        return [int(item.text) for item in items if item.text.strip().isdigit()]

    @allure.step('Дождаться заказа {number} в разделе «В работе»')
    def is_order_in_progress(self, number):
        return self.wait().until(lambda driver: int(number) in [
            int(item.text) for item in driver.find_elements(*L.IN_PROGRESS_ORDERS)
            if item.text.strip().isdigit()])
