import allure
import pytest
import requests
from tests.data.utils import json_healthy_returns, load_json_product_creation

from services.service_product import ServiceProducts

endpoint = "http://127.0.0.1:8000"

payload_model_data = load_json_product_creation()


def request_url(path):
    return requests.get(endpoint + path)


class TestUnitRouteProducts:

    @allure.title("verifying connection with api")
    def test_verifying_the_route_healthy(self):
        response = request_url("/healthy")
        assert response.status_code == 200
        data = response.json()
        assert data == json_healthy_returns()

    @allure.title("creating new products")
    def test_creating_new_products_and_verifying_if_the_logic_has_been_constructed(self):
        post_response = requests.post(endpoint + "/products/new-product", json=payload_model_data)
        assert post_response.status_code == 200
        data_post_response = post_response.json()
        id_user = data_post_response["id"]

        get_response = request_url(f"/products/{id_user}")
        assert get_response.status_code == 200
        data_get_response = get_response.json()
        assert data_get_response["product"]["id"] == id_user and \
               data_get_response["product"]["name"] == payload_model_data["name"] and \
               data_get_response["product"]["description"] == payload_model_data["description"] and \
               data_get_response["product"]["category"] == payload_model_data["category"] and \
               data_get_response["product"]["price"] == payload_model_data["price"] and \
               data_get_response["product"]["quantity_in_stock"] == payload_model_data["quantity_in_stock"] and \
                       data_get_response["product"]["in_stock"] == payload_model_data["in_stock"]
