import allure

from pages.feed_page import FeedPage
from pages.main_page import MainPage


@allure.feature('Лента заказов')
class TestOrderFeed:

    @allure.title('После нового заказа растёт счётчик «Выполнено за всё время»')
    def test_new_order_increases_total_counter(self, logged_in_driver):
        feed_page = FeedPage(logged_in_driver)
        main_page = MainPage(logged_in_driver)
        feed_page.open_feed()
        before = feed_page.get_total_done()

        main_page.open_main()
        main_page.make_order()
        feed_page.open_feed()

        assert feed_page.wait_total_done_greater_than(before) > before

    @allure.title('После нового заказа растёт счётчик «Выполнено за сегодня»')
    def test_new_order_increases_today_counter(self, logged_in_driver):
        feed_page = FeedPage(logged_in_driver)
        main_page = MainPage(logged_in_driver)
        feed_page.open_feed()
        before = feed_page.get_today_done()

        main_page.open_main()
        main_page.make_order()
        feed_page.open_feed()

        assert feed_page.wait_today_done_greater_than(before) > before

    @allure.title('Номер оформленного заказа появляется в разделе «В работе»')
    def test_new_order_appears_in_progress(self, logged_in_driver):
        main_page = MainPage(logged_in_driver)
        feed_page = FeedPage(logged_in_driver)

        number = main_page.make_order()
        feed_page.open_feed()

        assert feed_page.is_order_in_progress(number)
