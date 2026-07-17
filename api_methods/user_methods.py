import requests
import allure

from url import URL

class UserMethods:
    
    @staticmethod
    @allure.step('Создать пользователя')
    def register_user(body):
        return requests.post(URL.URL_REGISTER, data=body)
    
    @staticmethod
    @allure.step('Авторизовать пользователя')
    def login_user(body):
        return requests.post(URL.URL_LOGIN, data=body)
    
    @staticmethod
    @allure.step('Удалить пользователя')
    def delete_user(auth_token):
        return requests.delete(URL.URL_DELETE_USER, headers={'Authorization': auth_token})
    