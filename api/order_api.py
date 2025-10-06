from api.base_api import BaseApi
from src.data import Urls


class OrderApi(BaseApi):

    def __init__(self):
        super().__init__()
        self.order_creation_endpoint = Urls.ORDER_CREATION_ENDPOINT
        self.get_order_endpoint = Urls.USER_DELETION_UPDATE_ENDPOINT

    def create_order(self, order_data, access_token):
        headers = {"Authorization": access_token}
        return self.post(self.order_creation_endpoint, order_data, headers=headers)

    def get_order(self, access_token):
        headers = {"Authorization": access_token}
        return self.get(self.order_creation_endpoint, headers=headers)
