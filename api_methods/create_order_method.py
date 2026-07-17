import requests
import allure

from url import URL

class CreateOrderMethod:
    
    @staticmethod
    @allure.step('Создать заказ')
    def create_order(body, auth_token):
        return requests.post(URL.URL_CREATE_ORDER, data=body, headers={'Authorization': auth_token})
