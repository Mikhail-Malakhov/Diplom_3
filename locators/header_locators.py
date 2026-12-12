from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//header//p[text()='Конструктор']/parent::a")
    FEED_LINK = (By.XPATH, "//header//p[text()='Лента Заказов']/parent::a")
    ACCOUNT_LINK = (By.XPATH, "//header//p[text()='Личный Кабинет']/parent::a")
