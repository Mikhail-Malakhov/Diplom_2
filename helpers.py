import uuid


def generate_user():
    suffix = uuid.uuid4().hex[:10]
    return {
        'email': f'autotest_{suffix}@yandex.ru',
        'password': f'pass_{suffix}',
        'name': f'Autotest {suffix}',
    }
