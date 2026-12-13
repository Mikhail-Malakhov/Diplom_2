import allure
import pytest

from data import Messages
from methods.user_methods import UserMethods


@allure.feature('Создание пользователя')
class TestCreateUser:

    @allure.title('Можно создать уникального пользователя')
    def test_create_unique_user_success(self, user_payload):
        response = UserMethods.register(user_payload)
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert body['user'] == {'email': user_payload['email'], 'name': user_payload['name']}
        assert body['accessToken'].startswith('Bearer ') and body['refreshToken']

    @allure.title('Нельзя создать пользователя, который уже зарегистрирован')
    def test_create_existing_user_error(self, registered_user):
        payload, _ = registered_user

        response = UserMethods.register(payload)

        assert response.status_code == 403
        assert response.json() == {'success': False, 'message': Messages.USER_EXISTS}

    @allure.title('Нельзя создать пользователя без обязательного поля: {missing_field}')
    @pytest.mark.parametrize('missing_field', ['email', 'password', 'name'])
    def test_create_user_without_required_field_error(self, user_payload, missing_field):
        payload = {key: value for key, value in user_payload.items() if key != missing_field}

        response = UserMethods.register(payload)

        assert response.status_code == 403
        assert response.json() == {'success': False, 'message': Messages.REQUIRED_FIELDS}
