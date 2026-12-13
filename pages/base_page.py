import allure
from selenium.common.exceptions import ElementClickInterceptedException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from data import TIMEOUT
from locators.header_locators import HeaderLocators

# HTML5 drag-and-drop (react-dnd) не реагирует на ActionChains,
# поэтому события перетаскивания отправляются из JS.
DRAG_AND_DROP_JS = """
const source = arguments[0];
const target = arguments[1];
const dataTransfer = new DataTransfer();
const fire = (element, type) => element.dispatchEvent(
    new DragEvent(type, {bubbles: true, cancelable: true, dataTransfer: dataTransfer}));
fire(source, 'dragstart');
fire(target, 'dragenter');
fire(target, 'dragover');
fire(target, 'drop');
fire(source, 'dragend');
"""


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Создать ожидание на {timeout} с')
    def wait(self, timeout=TIMEOUT):
        # React перерисовывает элементы, поэтому устаревшие ссылки просто перечитываем
        return WebDriverWait(self.driver, timeout,
                             ignored_exceptions=(StaleElementReferenceException, ValueError))

    @allure.step('Открыть страницу {url}')
    def open(self, url):
        self.driver.get(url)

    @allure.step('Найти видимый элемент {locator}')
    def find_visible(self, locator):
        return self.wait().until(EC.visibility_of_element_located(locator))

    @allure.step('Проверить, что элемент {locator} отображается')
    def is_visible(self, locator):
        self.find_visible(locator)
        return True

    @allure.step('Проверить, что элемент {locator} скрыт')
    def is_invisible(self, locator):
        return self.wait().until(EC.invisibility_of_element_located(locator))

    @allure.step('Кликнуть по элементу {locator}')
    def click(self, locator):
        element = self.wait().until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            # кнопку может на мгновение перекрыть оверлей загрузки
            self.driver.execute_script('arguments[0].click();', element)

    @allure.step('Получить текст элемента {locator}')
    def get_text(self, locator):
        return self.find_visible(locator).text

    @allure.step('Ввести текст в поле {locator}')
    def type_text(self, locator, text):
        field = self.find_visible(locator)
        field.clear()
        field.send_keys(text)

    @allure.step('Перетащить элемент {source_locator} в {target_locator}')
    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_visible(source_locator)
        target = self.find_visible(target_locator)
        self.driver.execute_script(DRAG_AND_DROP_JS, source, target)

    @allure.step('Дождаться адреса {url}')
    def wait_url(self, url):
        self.wait().until(EC.url_to_be(url))

    @allure.step('Получить текущий адрес страницы')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Кликнуть «Конструктор» в шапке')
    def click_constructor_link(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)

    @allure.step('Кликнуть «Лента заказов» в шапке')
    def click_feed_link(self):
        self.click(HeaderLocators.FEED_LINK)
