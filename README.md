# Diplom_2
### Автотесты для проверки работы эндпоинтов API Stellar Burgers

### Реализованные сценарии

Составлены и проведены следующие тесты:

- `test_register_user.py` - создание пользователя

- `test_login_user.py` - авторизация пользователя

- `test_create_order.py` - создание заказа

### Структура проекта

- `api_methods` - пакет, содержащий файлы с API методами
- `tests` - пакет, содержащий тесты, разделенные по классам

### Запуск автотестов

**Установка зависимостей**

> `$ pip install -r requirements.txt`

**Запуск автотестов и формирование allure-отчета**

>  `$ pytest -v --alluredir=allure-results`
>  `$ allure generate allure-results -o allure-report --clean`

**Открытие allure-отчета в HTML**

>  `$ allure open allure-report`
