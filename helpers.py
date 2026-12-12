import uuid

import allure
import requests

from data import Urls


def generate_user():
    suffix = uuid.uuid4().hex[:10]
    return {
        'email': f'autotest_{suffix}@yandex.ru',
        'password': f'pass_{suffix}',
        'name': f'Autotest {suffix}',
    }


class UserApi:

    @staticmethod
    @allure.step('Создать пользователя')
    def register(payload):
        return requests.post(Urls.REGISTER, json=payload)

    @staticmethod
    @allure.step('Залогиниться')
    def login(payload):
        return requests.post(Urls.LOGIN, json=payload)

    @staticmethod
    @allure.step('Удалить пользователя')
    def delete(access_token):
        return requests.delete(Urls.USER, headers={'Authorization': access_token})


class OrderApi:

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
