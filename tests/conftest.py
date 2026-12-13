import pytest
from selenium import webdriver

from data import Urls
from helpers import generate_user
from methods.user_methods import UserMethods
from pages.login_page import LoginPage


def pytest_addoption(parser):
    parser.addoption('--headless', action='store_true', help='запускать браузеры без окна')


@pytest.fixture(params=['chrome', 'firefox'])
def driver(request):
    headless = request.config.getoption('--headless')
    if request.param == 'chrome':
        options = webdriver.ChromeOptions()
        options.add_argument('--window-size=1920,1080')
        if headless:
            options.add_argument('--headless=new')
        browser = webdriver.Chrome(options=options)
    else:
        options = webdriver.FirefoxOptions()
        options.add_argument('--width=1920')
        options.add_argument('--height=1080')
        if headless:
            options.add_argument('-headless')
        browser = webdriver.Firefox(options=options)
    browser.get(Urls.BASE_URL)
    yield browser
    browser.quit()


@pytest.fixture
def user():
    data = generate_user()
    token = UserMethods.register(data)
    yield data
    UserMethods.delete(token)


@pytest.fixture
def logged_in_driver(driver, user):
    LoginPage(driver).login(user['email'], user['password'])
    return driver
