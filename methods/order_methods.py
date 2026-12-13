import allure
import requests

from data import Urls


class OrderMethods:

    @staticmethod
    @allure.step('Получить список ингредиентов')
    def get_ingredient_ids():
        response = requests.get(Urls.INGREDIENTS)
        return [item['_id'] for item in response.json()['data']]

    @staticmethod
    @allure.step('Создать заказ')
    def create(ingredients, access_token=None):
        headers = {'Authorization': access_token} if access_token else {}
        return requests.post(Urls.ORDERS, json={'ingredients': ingredients}, headers=headers)
