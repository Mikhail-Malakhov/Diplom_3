import allure
import requests

from data import Urls


class UserMethods:

    @staticmethod
    @allure.step('Создать пользователя через API')
    def register(user):
        response = requests.post(Urls.API_REGISTER, json=user)
        return response.json()['accessToken']

    @staticmethod
    @allure.step('Удалить пользователя через API')
    def delete(access_token):
        requests.delete(Urls.API_USER, headers={'Authorization': access_token})
