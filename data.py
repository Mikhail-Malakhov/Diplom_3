class Urls:
    BASE_URL = 'https://stellarburgers.education-services.ru/'
    LOGIN_PAGE = f'{BASE_URL}login'
    FEED_PAGE = f'{BASE_URL}feed'

    API_REGISTER = f'{BASE_URL}api/auth/register'
    API_USER = f'{BASE_URL}api/auth/user'


# номер, который модалка заказа показывает, пока сервер не вернул настоящий
ORDER_NUMBER_PLACEHOLDER = '9999'

TIMEOUT = 15
# «Выполнено» считает только заказы в статусе done, сервер переводит заказ туда с задержкой
ORDER_DONE_TIMEOUT = 45
