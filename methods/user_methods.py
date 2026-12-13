import allure
import requests

from data import Urls


class UserMethods:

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
