import pytest

from helpers import OrderApi, UserApi, generate_user


@pytest.fixture
def user_payload():
    """Данные нового пользователя; если тест его создал — удаляем после теста."""
    payload = generate_user()
    yield payload
    response = UserApi.login(payload)
    if response.status_code == 200:
        UserApi.delete(response.json()['accessToken'])


@pytest.fixture
def registered_user(user_payload):
    """Зарегистрированный пользователь: (данные, accessToken)."""
    response = UserApi.register(user_payload)
    return user_payload, response.json()['accessToken']


@pytest.fixture(scope='session')
def ingredient_ids():
    return OrderApi.get_ingredient_ids()
