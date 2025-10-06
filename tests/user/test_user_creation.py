from api.user_api import UserApi
from src.data import ErrorMessages
import pytest
import allure


class TestUserCreation:

    @allure.title("Проверка создания пользователя с валидными данными")
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    def test_user_creation_unique(self, cleanup_user):
        user = UserApi()

        user_data = user.generate_user_data_valid()

        response = user.create_user(user_data)
        response_body = response.json()

        assert response.status_code == 200
        assert response_body.get("success") is True
        assert response_body["user"]["email"] == user_data["email"]
        assert response_body["user"]["name"] == user_data["name"]
        assert response_body["accessToken"] is not None
        assert response_body["refreshToken"] is not None

        access_token = response_body["accessToken"]
        cleanup_user(access_token)

    @allure.title("Проверка создания дубликата пользователя")
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    def test_user_creation_duplicate(self, cleanup_user):
        user = UserApi()

        user_data = user.generate_user_data_valid()

        response_creation = user.create_user(user_data)
        response_duplicate = user.create_user(user_data)

        response_body = response_duplicate.json()

        assert response_duplicate.status_code == 403
        assert response_body.get("success") is False
        assert response_body["message"] == ErrorMessages.USER_ALREADY_EXISTS_ERROR

        access_token = response_creation.json()["accessToken"]
        cleanup_user(access_token)

    @pytest.mark.parametrize(
        "user_data",
        [
            UserApi.generate_user_data_without_name,
            UserApi.generate_user_data_without_password,
            UserApi.generate_user_data_without_email,
        ],
    )
    @allure.title("Проверка создания пользователя без обязательных полей")
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    def test_user_creation_without_mandatory_field(self, user_data):
        user = UserApi()
        user_data = user_data()
        response = user.create_user(user_data)

        response_body = response.json()

        assert response.status_code == 403
        assert response_body.get("success") is False
        assert (
            response_body["message"] == ErrorMessages.MISSING_USER_FIELDS_ERROR
        )
