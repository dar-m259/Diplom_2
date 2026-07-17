import pytest
import allure

from api_methods.user_methods import UserMethods
from helpers import empty_field, wrong_field, optional_cleanup_not_logged_in

class TestRegisterUser:
    
    @allure.title('Успешная регистрация уникального пользователя')
    @allure.description('Проверяется, что можно успешно создать уникального пользователя')
    def test_register_unique_user_success(self, user_data_and_cleanup):
        with allure.step('Создать пользователя'):
            response = UserMethods.register_user(user_data_and_cleanup)

        assert response.status_code == 200
        assert response.json()['success'] == True
        assert "user" in response.json()
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title('Ошибка создания существующего пользователя')
    @allure.description('Проверяется, что при попытке создать в системе пользователя c существующим логином и паролем возвращается ошибка')
    def test_register_existing_user_error(self, created_user_data_and_cleanup):
        with allure.step('Попытаться повторно создать пользователя с имеющимися в системе данными'):
            response = UserMethods.register_user(created_user_data_and_cleanup)
        optional_cleanup_not_logged_in(response, created_user_data_and_cleanup)

        assert response.status_code == 403
        assert response.json() == {"success": False, "message": "User already exists"}

    @allure.title('Ошибка создания пользователя с существующим логином')
    @allure.description('Проверяется, что при попытке создать в системе пользователя c существующим логином возвращается ошибка')
    def test_register_user_with_existing_login(self, created_user_data_and_cleanup):
        with allure.step('Попытаться создать пользователя с уже существующим логином и отличающимся паролем'):
            response = UserMethods.register_user(wrong_field(created_user_data_and_cleanup.copy(), 'password'))

        assert response.status_code == 403
        assert response.json() == {"success": False, "message": "User already exists"}

    @allure.title('Ошибка пустого поля {field} при создании пользователя')
    @allure.description('Проверяется, что при попытке создать пользователя, оставив поле логин, пароль или имя пустым, возвращается ошибка')
    @pytest.mark.parametrize('field', ['email', 'password', 'name'])
    def test_register_user_empty_field_error(self, user_data, field):
        with allure.step('Попытаться создать пользователя, оставив одно из полей пустым'):
            response = UserMethods.register_user(empty_field(user_data, field))
        optional_cleanup_not_logged_in(response, user_data)

        assert response.status_code == 403
        assert response.json() == {"success": False, "message": "Email, password and name are required fields"}

    @allure.title('Ошибка всех пустых полей при создании пользователя')
    @allure.description('Проверяется, что при попытке создать пользователя, оставив все поля пустыми, возвращается ошибка')
    def test_register_user_all_fields_empty_error(self):
        empty_fields = {"email": "", "password": "", "name": ""}
        with allure.step('Попытаться создать пользователя, не заполняя поля'):
            response = UserMethods.register_user(empty_fields)
        optional_cleanup_not_logged_in(response, empty_fields)

        assert response.status_code == 403
        assert response.json() == {"success": False, "message": "Email, password and name are required fields"}
