from api.base_api import BaseApi
from src.data import Urls, UserData


class UserApi(BaseApi):

    def __init__(self):
        super().__init__()
        self.user_creation_endpoint = Urls.USER_CREATION_ENDPOINT
        self.user_login_endpoint = Urls.USER_LOGIN_ENDPOINT
        self.user_deletion_update_endpoint = Urls.USER_DELETION_UPDATE_ENDPOINT

    @staticmethod
    def generate_user_data_valid():
        return {
            "name": UserData.generate_random_name(),
            "password": UserData.generate_random_number(),
            "email": UserData.generate_random_email(),
        }

    @staticmethod
    def generate_user_data_without_name():
        return {
            "password": UserData.generate_random_number(),
            "email": UserData.generate_random_email(),
        }

    @staticmethod
    def generate_user_data_without_password():
        return {
            "name": UserData.generate_random_name(),
            "email": UserData.generate_random_email(),
        }

    @staticmethod
    def generate_user_data_without_email():
        return {
            "name": UserData.generate_random_name(),
            "password": UserData.generate_random_number(),
        }

    def create_user(self, user_data):
        return self.post(self.user_creation_endpoint, data=user_data)

    def user_login(self, user_data):
        return self.post(self.user_login_endpoint, data=user_data)

    def delete_user(self, access_token):
        headers = {"Authorization": access_token}
        return self.delete(self.user_deletion_update_endpoint, headers=headers)

    def user_data_update(self, user_data, access_token):
        headers = {"Authorization": access_token}
        return self.patch(
            self.user_deletion_update_endpoint, data=user_data, headers=headers
        )
