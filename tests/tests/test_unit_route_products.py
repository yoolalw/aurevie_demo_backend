import csv

import allure
import pytest
import requests
from tests.data.utils import json_healthy_returns, load_json_product_creation

from services.service_product import ServiceProducts

endpoint = "http://127.0.0.1:8000"

payload_model_data = load_json_product_creation()


def data_load_for_create_products():
    with open(
            r"C:\Users\WSC-Convidado\Documents\Aurevie\aurevie_demo_bck\tests\data\data_products.csv", newline="",
            encoding="utf-8-sig") as data_create_products:
        return list(csv.DictReader(data_create_products))


def request_url(path):
    return requests.get(endpoint + path)


class TestUnitRouteProducts:
    @allure.title("verifying connection with api")
    def test_verifying_the_route_healthy(self):
        response = request_url("/healthy")
        assert response.status_code == 200
        data = response.json()
        assert data == json_healthy_returns()

    @allure.title("creating new products with params")
    @pytest.mark.parametrize("product", data_load_for_create_products())
    def test_create_new_products(self, product):
        response_post = requests.post(url=endpoint + "/products/new-product", json={
            "name": product["name"],
            "description": product["description"],
            "category": product["category"],
            "price": product["price"],
            "quantity_in_stock": product["quantity_in_stock"],
            "in_stock": product["in_stock"],
            "img_product_url": product["img_product_url"],
        })
        assert response_post.status_code == int(product["expected_valid"])