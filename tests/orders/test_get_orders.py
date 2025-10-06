from api.order_api import OrderApi
from src.data import ErrorMessages
import allure
import pytest


class TestGetOrder:

    @allure.title("Проверка получения заказов конкретного пользователя с авторизацией")
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    def test_get_order_auth(self, create_order):
        order = OrderApi()
        access_token, order_data, _ = create_order

        response = order.get_order(access_token)

        assert response.status_code == 200
        response_body = response.json()
        assert response_body["success"] is True
        assert response_body["orders"][0]["ingredients"] == order_data["ingredients"]
        assert response_body["orders"][0]["status"] == "done"
        assert len(response_body["orders"]) == 1

    @allure.title("Проверка получения заказов конкретного пользователя без авторизации")
    @pytest.mark.flaky(reruns=2, reruns_delay=1)
    def test_get_order_no_auth(self, create_order):
        order = OrderApi()
        _, _, _ = create_order

        response = order.get_order(access_token=None)

        assert response.status_code == 401
        response_body = response.json()
        assert response_body["success"] is False
        assert response_body["message"] == ErrorMessages.AUTHORIZATION_ERROR
