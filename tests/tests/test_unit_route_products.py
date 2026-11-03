import csv
from pathlib import Path

import allure
import pytest
import requests
from tests.data.utils import json_healthy_returns, load_json_product_creation

from services.service_product import ServiceProducts

endpoint = "http://127.0.0.1:8000"

payload_model_data = load_json_product_creation()

data_products_path_str = "tests/data/data_products.csv"
data_products = Path(data_products_path_str)

data_products_auto_path_str = "tests/data/data_products_to_auto_create.csv"
data_products_auto = Path(data_products_auto_path_str)


def data_load_for_create_products():
    with open(data_products, newline="",
              encoding="utf-8-sig") as data_create_products:
        return list(csv.DictReader(data_create_products))


def data_load_for_auto_create_product():
    with open(data_products_auto, newline="", encoding="utf-8-sig") as data_create_auto_products:
        return list(csv.DictReader(data_create_auto_products))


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

    @allure.title("get all products in stock")
    def test_get_all_products_in_stock(self):
        response_get = request_url("/products")
        assert response_get.status_code == 200
        get_json = response_get.json()
        assert get_json == {"products": []}
        print(response_get.json())

    @allure.title("get product by id")
    @pytest.mark.parametrize("product", data_load_for_auto_create_product())
    def test_get_product_by_id(self, product):
        response_post_product = requests.post(endpoint + "/products/new-product", json={
            "name": product["name"],
            "description": product["description"],
            "category": product["category"],
            "price": product["price"],
            "quantity_in_stock": product["quantity_in_stock"],
            "in_stock": product["in_stock"],
            "img_product_url": product["img_product_url"]
        })
        assert response_post_product.status_code == 200
        data_response_post_product = response_post_product.json()
        id = data_response_post_product["id"]
        print(id)

        response_get_product_by_id = request_url(f"/products/{id}")
        assert response_get_product_by_id.status_code == 200
        data_response_get_product_by_id = response_get_product_by_id.json()
        assert id == data_response_get_product_by_id["product"]["id"]


