import allure

from locators.main_page_locators import MainPageLocators
from pages.feed_page import FeedPage
from pages.main_page import MainPage


@allure.feature('Основная функциональность')
class TestMainFunctionality:

    @allure.title('Клик по «Конструктор» открывает конструктор')
    def test_click_constructor_opens_constructor(self, driver):
        feed_page = FeedPage(driver)
        feed_page.open_feed()

        feed_page.click_constructor_link()

        assert MainPage(driver).is_opened()

    @allure.title('Клик по «Лента заказов» открывает ленту заказов')
    def test_click_feed_opens_feed(self, driver):
        main_page = MainPage(driver)
        main_page.open_main()

        main_page.click_feed_link()

        assert FeedPage(driver).is_opened()

    @allure.title('Клик по ингредиенту открывает окно с его деталями')
    def test_click_ingredient_opens_details(self, driver):
        main_page = MainPage(driver)
        main_page.open_main()
        name = main_page.get_ingredient_name(MainPageLocators.FIRST_SAUCE)

        main_page.click_ingredient(MainPageLocators.FIRST_SAUCE)

        assert main_page.is_ingredient_details_opened()
        assert main_page.get_ingredient_details_name() == name

    @allure.title('Окно с деталями ингредиента закрывается кликом по крестику')
    def test_close_ingredient_details_by_cross(self, driver):
        main_page = MainPage(driver)
        main_page.open_main()
        main_page.click_ingredient(MainPageLocators.FIRST_SAUCE)
        main_page.is_ingredient_details_opened()

        main_page.close_modal()

        assert main_page.is_modal_closed()

    @allure.title('При добавлении ингредиента в заказ его счётчик увеличивается')
    def test_add_ingredient_increases_counter(self, driver):
        main_page = MainPage(driver)
        main_page.open_main()
        before = main_page.get_ingredient_counter(MainPageLocators.FIRST_SAUCE)

        main_page.add_ingredient_to_order(MainPageLocators.FIRST_SAUCE)

        assert main_page.wait_ingredient_counter(MainPageLocators.FIRST_SAUCE, before + 1) == before + 1
