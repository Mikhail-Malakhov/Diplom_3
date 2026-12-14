## Задание 3: UI-автотесты Stellar Burgers

Тестируемый сайт: https://stellarburgers.education-services.ru

Каждый тест запускается в Google Chrome и Mozilla Firefox (параметризованная фикстура `driver`).
Элементы описаны по паттерну Page Object, отчёт — Allure.

### Покрытые сценарии

**Основная функциональность** (`tests/test_main_functionality.py`)
- переход по клику на «Конструктор»;
- переход по клику на «Лента заказов»;
- клик по ингредиенту открывает всплывающее окно с деталями;
- всплывающее окно закрывается кликом по крестику;
- при добавлении ингредиента в заказ его счётчик увеличивается.

**Лента заказов** (`tests/test_order_feed.py`)
- после создания заказа растёт счётчик «Выполнено за всё время»;
- после создания заказа растёт счётчик «Выполнено за сегодня»;
- номер оформленного заказа появляется в разделе «В работе».

Для тестов ленты пользователь создаётся через API, входит через UI и удаляется после теста.

### Структура проекта

- `locators/` — локаторы элементов по страницам
- `pages/` — Page Object: `BasePage` (общие действия и шапка), `MainPage`, `FeedPage`, `LoginPage`
- `tests/` — тесты и фикстуры (`conftest.py`)
- `data.py` — URL и константы, `helpers.py` — генерация тестовых данных пользователя
- `methods/user_methods.py` — создание и удаление пользователя через API
- `allure_results/` — результаты прогона для Allure-отчёта
- `allure_report.html` — готовый Allure-отчёт одним файлом (открывается в браузере без сервера)

### Запуск

```
pip install -r requirements.txt
pytest                 # Chrome и Firefox
pytest -k chrome       # только Chrome
pytest --headless      # без окон браузера
allure generate allure_results --single-file --clean -o allure-report
```

Готовый отчёт из `allure-report/index.html` сохранён в корне как `allure_report.html`.

Драйверы браузеров Selenium скачивает сам (Selenium Manager); сами браузеры должны быть установлены.
