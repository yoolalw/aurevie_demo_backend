import allure
import pytest
import requests
from tests.data.utils import load_json

from services.service_product import ServiceProducts

@allure.title("verifying connection with api")
def test_verifying_the_route_healthy():
    url = "http://127.0.0.1:8000/healthy"
    response = requests.get(url)
    assert response.status_code == 200
    data = response.content
    assert data == b'{"message":"Everything is ok!"}'

# @allure.title("creating new products")
# def test_creating_new_products_and_verifying_if_the_logic_has_been_constructed():
