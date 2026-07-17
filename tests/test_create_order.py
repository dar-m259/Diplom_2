import pytest
import allure


from api_methods.create_order_method import CreateOrderMethod
from data import data, wrong_data, wrong_data_1, wrong_data_2

class TestCreateOeder:
    
    @allure.title('Успешное создание заказа авторизованным пользователем')
    @allure.description('Проверяется, что авторизованный пользователь может успешно создать заказ')
    def test_create_order_authorized_success(self, logged_in_user_token):
        with allure.step('Авторизоваться, создать заказ'):
            response = CreateOrderMethod.create_order(data, logged_in_user_token)

        assert response.status_code == 200
        assert response.json()['success'] == True
        assert "name" in response.json()
        assert "order" in response.json()
        
    @allure.title('Ошибка при создании заказа с неверным хэшем ингредиента авторизованным пользователем')
    @allure.description('Проверяется, что при попытке создать заказ с неверным хэшем ингредиента авторизованным пользователем возвращается ошибка с кодом 500')
    @pytest.mark.parametrize('data', [wrong_data, wrong_data_1, wrong_data_2])
    def test_create_order_authorized_wrong_hash_error(self, logged_in_user_token, data):
        with allure.step('Авторизоваться, попытаться создать заказ с неверным хэшем ингредиента'):
            response = CreateOrderMethod.create_order(data, logged_in_user_token)

        assert response.status_code == 500

    @allure.title('Ошибка при создании заказа без ингредиентов авторизованным пользователем')
    @allure.description('Проверяется, что при попытке создать заказ без ингредиентов авторизованным пользователем возвращается ошибка добавления ингредиентов')
    def test_create_order_authorized_no_ingredients_error(self, logged_in_user_token):
        with allure.step('Авторизоваться, попытаться создать заказ без ингредиентов'):
            response = CreateOrderMethod.create_order('', logged_in_user_token)
        
        assert response.status_code == 400
        assert response.json() == {"success": False, "message": "Ingredient ids must be provided"}

    @allure.title('Ошибка при создании заказа неавторизованным пользователем')
    @allure.description('Проверяется, что при попытке создать заказ неавторизованным пользователем возвращается ошибка авторизации')
    def test_create_order_unauthorized_error(self):
        with allure.step('Попытаться создать заказ без авторизации'):
            response = CreateOrderMethod.create_order(data, '')

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": "You should be authorised"}

    @allure.title('Ошибка при создании заказа неавторизованным пользователем с неверным хэшем ингредиентов')
    @allure.description('Проверяется, что при попытке создать заказ неавторизованным пользователем с неврным хэшем ингредиентов возвращается ошибка авторизации')
    @pytest.mark.parametrize('data', [wrong_data, wrong_data_1, wrong_data_2])
    def test_create_order_unauthorized_wrong_hash_error(self, data):
        with allure.step('Попытаться создать заказ без авторизации с неверным хэшем ингредиентов'):
            response = CreateOrderMethod.create_order(data, '')

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": "You should be authorised"}

    @allure.title('Ошибка при создании заказа неавторизованным пользователем без ингредиентов')
    @allure.description('Проверяется, что при попытке создать заказ неавторизованным пользователем без ингредиентов возвращается ошибка авторизации')
    def test_create_order_unauthorized_no_ingredients_error(self):
        with allure.step('Попытаться создать заказ без авторизации без ингредиентов'):
            response = CreateOrderMethod.create_order('', '')

        assert response.status_code == 401
        assert response.json() == {"success": False, "message": "You should be authorised"}
