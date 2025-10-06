import random
from faker import Faker

fake = Faker()


class Urls:
    BASE_URL = "https://stellarburgers.nomoreparties.site"
    USER_CREATION_ENDPOINT = "/api/auth/register"
    USER_LOGIN_ENDPOINT = "/api/auth/login"
    USER_DELETION_UPDATE_ENDPOINT = "/api/auth/user"
    ORDER_CREATION_ENDPOINT = "/api/orders"
    GET_INGREDIENTS_ENDPOINT = "/api/ingredients"


class UserData:

    @staticmethod
    def generate_random_name():
        return fake.name()

    @staticmethod
    def generate_random_number():
        return str(random.randint(100000, 999999))

    @staticmethod
    def generate_random_email():
        return fake.email()


INGREDIENT_IDS = {
    "bun": [
        "61c0c5a71d1f82001bdaaa6d",
        "61c0c5a71d1f82001bdaaa6c",
    ],
    "main": [
        "61c0c5a71d1f82001bdaaa6f",
        "61c0c5a71d1f82001bdaaa70",
        "61c0c5a71d1f82001bdaaa71",
        "61c0c5a71d1f82001bdaaa6e",
        "61c0c5a71d1f82001bdaaa76",
        "61c0c5a71d1f82001bdaaa77",
        "61c0c5a71d1f82001bdaaa78",
        "61c0c5a71d1f82001bdaaa79",
        "61c0c5a71d1f82001bdaaa7a",
    ],
    "sauce": [
        "61c0c5a71d1f82001bdaaa72",
        "61c0c5a71d1f82001bdaaa73",
        "61c0c5a71d1f82001bdaaa74",
        "61c0c5a71d1f82001bdaaa75",
    ],
    "invalid_hash": [
        "61c0c5a71d1f82001baaa72",
        "61c0c5a71d1f8201bdaaa73",
        "61c0c5a71d1f82001baaa74",
        "61c0c5a71d1f82001ybdaaa75",
    ],
}

class ErrorMessages:

    AUTHORIZATION_ERROR = "You should be authorised"
    MISSING_INGREDIENT_IDS_ERROR = "Ingredient ids must be provided"
    MISSING_USER_FIELDS_ERROR = "Email, password and name are required fields"
    USER_ALREADY_EXISTS_ERROR = "User already exists"
    INVALID_CREDENTIALS_ERROR = "email or password are incorrect"
