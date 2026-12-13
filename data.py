class Urls:
    BASE_URL = 'https://stellarburgers.education-services.ru'
    REGISTER = f'{BASE_URL}/api/auth/register'
    LOGIN = f'{BASE_URL}/api/auth/login'
    USER = f'{BASE_URL}/api/auth/user'
    INGREDIENTS = f'{BASE_URL}/api/ingredients'
    ORDERS = f'{BASE_URL}/api/orders'


class Messages:
    USER_EXISTS = 'User already exists'
    REQUIRED_FIELDS = 'Email, password and name are required fields'
    INCORRECT_CREDENTIALS = 'email or password are incorrect'
    NO_INGREDIENTS = 'Ingredient ids must be provided'
    INCORRECT_IDS = 'One or more ids provided are incorrect'
    INTERNAL_ERROR = 'Internal Server Error'


class OrderData:
    # id правильного формата (24 hex-символа), которого нет в базе
    NONEXISTENT_INGREDIENT = '60d3b41abdacab0026a733c0'
    # строка, которая вообще не является id
    BROKEN_INGREDIENT = 'not-a-valid-hash'
