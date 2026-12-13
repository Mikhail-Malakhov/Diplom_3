from selenium.webdriver.common.by import By


class MainPageLocators:
    TITLE = (By.XPATH, "//h1[text()='Соберите бургер']")

    BUN = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')]"
                     "[.//img[@alt='Краторная булка N-200i']]")
    SAUCE = (By.XPATH, "//a[contains(@class, 'BurgerIngredient_ingredient')]"
                       "[.//img[@alt='Соус фирменный Space Sauce']]")
    INGREDIENT_NAME = (By.XPATH, ".//p[contains(@class, 'BurgerIngredient_ingredient__text')]")
    INGREDIENT_COUNTER = (By.XPATH, ".//p[contains(@class, 'counter_counter__num')]")

    CONSTRUCTOR_BASKET = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    ORDER_BUTTON = (By.XPATH, "//button[text()='Оформить заказ']")

    OPENED_MODAL = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]"
                                    "//button[contains(@class, 'Modal_modal__close')]")
    INGREDIENT_DETAILS_TITLE = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]"
                                          "//h2[text()='Детали ингредиента']")
    INGREDIENT_DETAILS_NAME = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]"
                                         "//p[contains(@class, 'text_type_main-medium')]")
    ORDER_NUMBER = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]"
                              "//p[text()='идентификатор заказа']/preceding-sibling::h2")
