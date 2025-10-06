from api.user_api import UserApi
import pytest
import allure


class TestUserDataUpdate:

    @pytest.mark.parametrize(
        "field_to_update, new_value",
        [
            ("name", "New Name"),
            ("email", "newemail100500@example.com"),
            ("password", "newpassword123"),
        ],
    )
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    @allure.title("Проверка обновления данных пользователя без авторизации")
    def test_update_user_data_without_login(
        self, field_to_update, new_value, cleanup_user
    ):
        user = UserApi()
        user_data = user.generate_user_data_valid()
        response = user.create_user(user_data)
        assert response.status_code == 200
        access_token = response.json()["accessToken"]

        user_new_data = user_data.copy()
        user_new_data[field_to_update] = new_value

        response = user.user_data_update(user_new_data, access_token=None)

        response = user.user_data_update(user_new_data, access_token=None)
        assert response.status_code == 401
        response_body = response.json()
        assert response_body.get("success") is False

        cleanup_user(access_token)

    @pytest.mark.parametrize(
        "field_to_update, new_value",
        [
            ("name", "New Name 300"),
            ("email", "newemail100500@yandex.ru"),
            ("password", "newpassword1sdfs23"),
        ],
    )
    @allure.title("Проверка обновления данных пользователя с авторизацией")
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    def test_update_name_with_login(self, field_to_update, new_value, cleanup_user):
        user = UserApi()
        user_data = user.generate_user_data_valid()
        response = user.create_user(user_data)
        assert response.status_code == 200
        access_token = response.json()["accessToken"]

        user_new_data = user_data.copy()
        user_new_data[field_to_update] = new_value
        response = user.user_data_update(user_new_data, access_token)

        assert response.status_code == 200
        response_after_update = response.json()

        assert response_after_update.get("success") is True
        assert response_after_update["user"]["email"] == user_new_data["email"]
        assert response_after_update["user"]["name"] == user_new_data["name"]

        cleanup_user(access_token)
