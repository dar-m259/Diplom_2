import pytest
import allure

from api_methods.user_methods import UserMethods
from helpers import login_data, wrong_field, empty_field, optional_cleanup_logged_in

class TestLoginUser:
    
    @allure.title('Успешная авторизация существующего пользователя')
    @allure.description('Проверяется, что авторизация существующего пользователя проходит успешно')
    def test_login_user_success(self, created_user_data):
        with allure.step('Создать пользователя и авторизоваться с его данными'):
            response = UserMethods.login_user(login_data(created_user_data))
        optional_cleanup_logged_in(response)

        assert response.status_code == 200
        assert response.json()['success'] == True
        assert "user" in response.json()
        assert "accessToken" in response.json()
        assert "refreshToken" in response.json()

    @allure.title('Ошибка неверного {field} при авторизации пользователя')
    @allure.description('Проверяется, что при попытке войти в профиль с неверным логином или паролем возвращается ошибка неверных данных')
    @pytest.mark.parametrize('field', ['email', 'password'])
    def test_login_user_wrong_email_or_password_error(self, created_user_data_and_cleanup, field):
        with allure.step('Создать пользователя и попытаться войти в систему с ошибкой в одном из полей'):
            response = UserMethods.login_user(wrong_field(login_data(created_user_data_and_cleanup), field))

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": "email or password are incorrect"}

    @allure.title('Ошибка неверного логина и пароля при авторизации пользователя')
    @allure.description('Проверяется, что при попытке войти в профиль с неверным логином и паролем возвращается ошибка неверных данных')
    def test_login_user_wrong_email_and_password_error(self, user_data):
        with allure.step('Попытаться войти в систему с несуществующими логином и паролем'):
            response = UserMethods.login_user(login_data(user_data))

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": "email or password are incorrect"}

    @allure.title('Ошибка пустого поля {field} при авторизации пользователя')
    @allure.description('Проверяется, что при попытке войти в профиль с пустым полем логина или пароля возвращается ошибка неверных данных')
    @pytest.mark.parametrize('field', ['email', 'password'])
    def test_login_user_empty_email_or_password_field_error(self, created_user_data_and_cleanup, field):
        with allure.step('Создать пользователя и попытаться войти в профиль, оставив одно из полей пустым'):
            response = UserMethods.login_user(empty_field(login_data(created_user_data_and_cleanup), field))

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": "email or password are incorrect"}

    @allure.title('Ошибка всех пустых полей при авторизации пользователя')
    @allure.description('Проверяется, что при попытке войти в профиль с пустыми полями логина и пароля возвращается ошибка неверных данных')
    def test_login_user_all_fields_empty_error(self):
        empty_fields = {"email": "", "password": ""}
        with allure.step('Попытаться войти в профиль, не заполнив поля логин и пароль'):
            response = UserMethods.login_user(empty_fields)

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": "email or password are incorrect"}       
