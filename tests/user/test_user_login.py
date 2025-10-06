from api.user_api import UserApi
from src.data import ErrorMessages
import allure
import pytest


class TestUserLogin:

    @allure.title("Проверка авторизации существующего юзера")
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    def test_exist_user_login(self, cleanup_user):
        user = UserApi()

        user_data = user.generate_user_data_valid()
        user.create_user(user_data)

        response_login = user.user_login(user_data)
        response_body = response_login.json()

        assert response_login.status_code == 200
        assert response_body.get("success") is True
        assert response_body["user"]["email"] == user_data["email"]
        assert response_body["user"]["name"] == user_data["name"]
        assert response_body["accessToken"] is not None
        assert response_body["refreshToken"] is not None

        access_token = response_body["accessToken"]
        cleanup_user(access_token)

    @allure.title("Проверка авторизации пользователя с некорректными данными")
    @pytest.mark.parametrize(
        "email,password", [("valid", "xxxxxx"), ("xxxxxx@example.com", "valid")]
    )
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    def test_user_with_invalid_data(self, create_delete_user, email, password):
        user_data = create_delete_user
        _, user_data = create_delete_user
        user_api = UserApi()

        login_data = {
            "email": user_data["email"] if email == "valid" else email,
            "password": user_data["password"] if password == "valid" else password,
        }

        response = user_api.user_login(login_data)
        body = response.json()

        assert response.status_code == 401
        assert body.get("success") is False
        assert body["message"] == ErrorMessages.INVALID_CREDENTIALS_ERROR
