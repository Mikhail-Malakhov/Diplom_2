import pytest

from helpers import generate_user
from methods.order_methods import OrderMethods
from methods.user_methods import UserMethods


@pytest.fixture
def user_payload():
    """Данные нового пользователя; если тест его создал — удаляем после теста."""
    payload = generate_user()
    yield payload
    response = UserMethods.login(payload)
    if response.status_code == 200:
        UserMethods.delete(response.json()['accessToken'])


@pytest.fixture
def registered_user(user_payload):
    """Зарегистрированный пользователь: (данные, accessToken)."""
    response = UserMethods.register(user_payload)
    return user_payload, response.json()['accessToken']


@pytest.fixture(scope='session')
def ingredient_ids():
    return OrderMethods.get_ingredient_ids()
