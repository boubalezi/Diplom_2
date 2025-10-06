import pytest
from api.user_api import UserApi
from api.order_api import OrderApi
from src.data import INGREDIENT_IDS


@pytest.fixture
def create_login_delete_user():
    user_api = UserApi()
    user_data = user_api.generate_user_data_valid()

    create_response = user_api.create_user(user_data)
    create_response.raise_for_status()

    login_response = user_api.user_login(user_data)
    access_token = login_response.json().get("accessToken")

    yield access_token, user_data

    if access_token:
        delete_response = user_api.delete_user(access_token)
        assert delete_response.status_code == 202


@pytest.fixture
def create_delete_user():
    user_api = UserApi()
    user_data = user_api.generate_user_data_valid()

    create_response = user_api.create_user(user_data)
    assert create_response.status_code == 200
    access_token = create_response.json().get("accessToken")
    assert access_token is not None

    yield access_token, user_data

    if access_token:
        delete_response = user_api.delete_user(access_token)
        assert delete_response.status_code == 202


@pytest.fixture
def create_order():
    user_api = UserApi()
    user_data = user_api.generate_user_data_valid()

    create_response = user_api.create_user(user_data)
    assert create_response.status_code == 200
    access_token = create_response.json().get("accessToken")
    assert access_token is not None

    order_api = OrderApi()
    order_data = {"ingredients": [INGREDIENT_IDS["bun"][0], INGREDIENT_IDS["sauce"][0]]}
    response_create_order = order_api.create_order(order_data, access_token)
    assert response_create_order.status_code == 200

    yield access_token, order_data, user_data

    if access_token:
        delete_response = user_api.delete_user(access_token)
        assert delete_response.status_code == 202


@pytest.fixture
def cleanup_user():
    created_tokens = []

    def add_token(token):
        created_tokens.append(token)

    yield add_token

    user_api = UserApi()
    for token in created_tokens:
        if token:
            delete_response = user_api.delete_user(token)
            assert delete_response.status_code == 202
