import allure
import pytest

from data import Messages, OrderData
from methods.order_methods import OrderMethods


@allure.feature('Создание заказа')
class TestCreateOrder:

    @allure.title('Авторизованный пользователь может создать заказ с ингредиентами')
    def test_create_order_with_auth_and_ingredients_success(self, registered_user, ingredient_ids):
        payload, token = registered_user

        response = OrderMethods.create(ingredient_ids[:2], token)
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True and body['name']
        assert isinstance(body['order']['number'], int)
        assert body['order']['owner']['email'] == payload['email']
        assert [item['_id'] for item in body['order']['ingredients']] == ingredient_ids[:2]

    @allure.title('Заказ без авторизации создаётся, но без владельца')
    def test_create_order_without_auth_success(self, ingredient_ids):
        response = OrderMethods.create(ingredient_ids[:2])
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True and body['name']
        assert isinstance(body['order']['number'], int)
        assert 'owner' not in body['order']

    @allure.title('Нельзя создать заказ без ингредиентов (авторизация: {with_auth})')
    @pytest.mark.parametrize('with_auth', [True, False])
    def test_create_order_without_ingredients_error(self, registered_user, with_auth):
        _, token = registered_user

        response = OrderMethods.create([], token if with_auth else None)

        assert response.status_code == 400
        assert response.json() == {'success': False, 'message': Messages.NO_INGREDIENTS}

    @allure.title('Заказ с несуществующим id ингредиента возвращает 400')
    def test_create_order_with_nonexistent_ingredient_error(self, registered_user):
        _, token = registered_user

        response = OrderMethods.create([OrderData.NONEXISTENT_INGREDIENT], token)

        assert response.status_code == 400
        assert response.json() == {'success': False, 'message': Messages.INCORRECT_IDS}

    @allure.title('Заказ с неверным хешем ингредиента возвращает 500')
    def test_create_order_with_invalid_hash_error(self, registered_user):
        _, token = registered_user

        response = OrderMethods.create([OrderData.BROKEN_INGREDIENT], token)

        assert response.status_code == 500
        assert Messages.INTERNAL_ERROR in response.text
