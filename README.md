# Sprint_7 — API-автотесты сервиса «Яндекс.Самокат»

Проект содержит API-автотесты для учебного сервиса
[«Яндекс.Самокат»](https://qa-scooter.education-services.ru). Документация
API: [qa-scooter.education-services.ru/docs/](https://qa-scooter.education-services.ru/docs/).
Базовый URL API: `https://qa-scooter.education-services.ru/api/v1`.

Тесты написаны на Python с использованием `requests`, `pytest` и
`allure-pytest`. Перед написанием тестов поведение ручек было проверено
вручную HTTP-запросами.

## Покрытие API

В проекте 27 тестов. Для каждой ручки создан отдельный тестовый модуль
и отдельный класс:

| Модуль | Класс | Ручка | Что проверяется |
| --- | --- | --- | --- |
| `tests/test_create_courier.py` | `TestCreateCourier` | `POST /courier` | успешное создание, `{"ok": true}`, код 201, дубликат логина — 409, отсутствие `login` или `password` — 400 |
| `tests/test_login_courier.py` | `TestLoginCourier` | `POST /courier/login` | успешный вход и возврат `id`, неверный логин, неверный пароль, несуществующий пользователь, отсутствие обязательного поля |
| `tests/test_create_order.py` | `TestCreateOrder` | `POST /orders` | параметризация по цветам: `BLACK`, `GREY`, оба цвета и заказ без цвета; код 201 и наличие `track` |
| `tests/test_get_orders.py` | `TestGetOrders` | `GET /orders` | код 200 и список заказов в поле `orders` |
| `tests/test_delete_courier.py` | `TestDeleteCourier` | `DELETE /courier/:id` | успешное удаление, повторное удаление, запрос без `id`, несуществующий `id` |
| `tests/test_accept_order.py` | `TestAcceptOrder` | `PUT /orders/accept/:id?courierId=...` | успешное принятие, отсутствие `courierId`, неверный `courierId`, отсутствие `id` заказа, неверный `id` заказа |
| `tests/test_get_order_by_track.py` | `TestGetOrderByTrack` | `GET /orders/track?t=...` | успешное получение заказа, запрос без номера, несуществующий заказ |

В каждом тесте проверяются и код ответа, и тело ответа. Для создания заказа
используется параметризация `ORDER_COLOR_CASES`. Для проверки обязательных
полей также используются параметризованные наборы из `test_data.py`.

## Структура проекта

```text
Sprint_7/
├── conftest.py                       # все фикстуры и очистка данных
├── test_data.py                      # параметризованные наборы данных
├── pytest.ini                        # настройки pytest и Allure
├── requirements.txt                  # requests, pytest, allure-pytest
├── README.md
├── .gitignore
├── api/
│   ├── __init__.py
│   ├── base_api.py                   # BaseApi: HTTP-сессия и отправка запросов
│   ├── courier_api.py                # запросы к ручкам курьеров
│   └── order_api.py                  # запросы к ручкам заказов
├── utils/
│   ├── __init__.py
│   └── generators.py                 # генерация уникальных курьеров и заказов
├── tests/
│   ├── __init__.py
│   ├── test_create_courier.py
│   ├── test_login_courier.py
│   ├── test_create_order.py
│   ├── test_get_orders.py
│   ├── test_delete_courier.py
│   ├── test_accept_order.py
│   └── test_get_order_by_track.py
├── allure-results/                   # исходные Allure-результаты прогона
└── allure-report/                    # сгенерированный статический Allure-отчёт
```

Все HTTP-запросы инкапсулированы в `api/base_api.py`, `api/courier_api.py`
и `api/order_api.py`. В тестах нет прямых запросов через `requests`, URL
ручек и параметров запросов — только вызовы методов API-клиентов и проверки.
Тестовые модули содержат только тестовые классы с тестовыми методами;
константы параметризации находятся в `test_data.py`.

## Требования

- Python 3.10+ (тесты проверены на Python 3.14).
- Доступ в интернет к учебному стенду.
- Java и Allure CLI нужны только для повторной генерации HTML-отчёта.
  Готовый отчёт уже лежит в `allure-report/`.

## Установка

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
```

## Запуск тестов и генерация отчёта

`pytest.ini` уже содержит `--alluredir=allure-results --clean-alluredir`,
поэтому обычный запуск создаёт свежие Allure-результаты:

```powershell
py -m pytest -v
```

Генерация и просмотр отчёта (Allure CLI должен быть установлен и доступен
в `PATH`):

```powershell
allure generate allure-results -o allure-report --clean
allure open allure-report
```

Просмотр без `allure open`:

```powershell
py -m http.server 8000 --directory allure-report
```

Отчёт будет доступен по адресу `http://localhost:8000`.

## Независимость тестов и очистка данных

- Каждый тест получает собственные экземпляры API-клиентов и не зависит
  от порядка запуска или результатов других тестов.
- Все шаги создания тестовых данных выполняются в самих тестах через
  API-клиенты: фикстуры не заменяют действия теста и не регистрируют
  курьеров или заказы в предусловиях.
- После создания курьера тест передаёт его данные в `cleanup.add_courier()`,
  после создания заказа — `track` в `cleanup.add_order()`. Фикстура
  `cleanup` только хранит реестр созданных данных и выполняет очистку
  после теста.
- Доступный заказ после теста отменяется через `PUT /orders/cancel`.
  Если заказ уже принят курьером, он завершается через
  `PUT /orders/finish/:id`, чтобы не оставлять его в работе. Отдельной
  ручки удаления заказа в API нет. Курьеры удаляются через
  `DELETE /courier/:id`.
- Успешные запросы создают реальные тестовые данные на учебном стенде,
  но после каждого теста они переводятся в конечное состояние или удаляются.
- Тесты атомарны: подготовительные запросы (создание курьера, логин,
  создание заказа, получение его `id`) выполняются без ассертов. Проверки
  относятся только к поведению целевой ручки, находятся в конце теста,
  и после первого `assert` в тесте больше нет шагов.

## Особенности учебного стенда

- На стенде обязательными для создания курьера являются `login` и `password`.
  Без `firstName` курьер создаётся, поэтому в тестах отсутствия обязательного
  поля проверяются `login` и `password`.
- При удалении курьера или принятии заказа без ID в пути стенд возвращает
  `404 {"code": 404, "message": "Not Found."}`; тесты проверяют фактическое
  поведение стенда.
- Тексты ошибок также проверяются по фактическим ответам стенда.

## Результат прогона

```text
27 passed in 6.69s
```

Allure-отчёт `allure-report/index.html`: 27 успешных тестов, 0 ошибок,
0 пропусков.
