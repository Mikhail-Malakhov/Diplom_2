import allure
import pytest

from data import Messages
from methods.user_methods import UserMethods


@allure.feature('Логин пользователя')
class TestLoginUser:

    @allure.title('Существующий пользователь может войти')
    def test_login_existing_user_success(self, registered_user):
        payload, _ = registered_user

        response = UserMethods.login({'email': payload['email'], 'password': payload['password']})
        body = response.json()

        assert response.status_code == 200
        assert body['success'] is True
        assert body['user'] == {'email': payload['email'], 'name': payload['name']}
        assert body['accessToken'].startswith('Bearer ') and body['refreshToken']

    @allure.title('Нельзя войти с неверными данными: {case}')
    @pytest.mark.parametrize('case, wrong_email, wrong_password', [
        ('неверный логин', True, False),
        ('неверный пароль', False, True),
        ('неверные логин и пароль', True, True),
    ])
    def test_login_with_wrong_credentials_error(self, registered_user, case, wrong_email, wrong_password):
        payload, _ = registered_user
        credentials = {
            'email': f'wrong_{payload["email"]}' if wrong_email else payload['email'],
            'password': f'wrong_{payload["password"]}' if wrong_password else payload['password'],
        }

        response = UserMethods.login(credentials)

        assert response.status_code == 401
        assert response.json() == {'success': False, 'message': Messages.INCORRECT_CREDENTIALS}
