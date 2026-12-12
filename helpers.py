import uuid

import allure
import requests

from data import Urls


def generate_user():
    suffix = uuid.uuid4().hex[:10]
    return {
        'email': f'autotest_ui_{suffix}@yandex.ru',
        'password': f'pass_{suffix}',
        'name': f'UI {suffix}',
    }


@allure.step('Создать пользователя через API')
def register_user(user):
    response = requests.post(Urls.API_REGISTER, json=user)
    return response.json()['accessToken']


@allure.step('Удалить пользователя через API')
def delete_user(access_token):
    requests.delete(Urls.API_USER, headers={'Authorization': access_token})
