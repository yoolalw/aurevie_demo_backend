from unittest.mock import Mock, MagicMock

import allure
import pytest
from fastapi import HTTPException

from schemas.schema_product import CreateProduct, ReduceStockOfProduct
from services.service_product import ServiceProducts


class TestServiceProducts:

    def setup_method(self):
        self.db = MagicMock()
        self.service = ServiceProducts(self.db)

    @pytest.mark.parametrize("id, name, description, category, price, quantity_in_stock, in_stock, img_product_url", [
        (1, "Makeup_01", "Glossy results", "Makeup", 139.99, 23, True, "http://...."),
        (2, "Makeup_02", "Matte results", "Makeup", 149.99, 21, True, "http://...."),
        (3, "Cosmetic_01", "Glossy skin", "Cosmetic", 109.99, 12, True, "http://....")
    ])
    def test_ut_00_prod(self, id, name, description, category, price, quantity_in_stock, in_stock, img_product_url):
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "id": id,
            "name": name,
            "description": description,
            "category": category,
            "price": price,
            "quantity_in_stock": quantity_in_stock,
            "in_stock": in_stock,
            "img_product_url": img_product_url
        }
        params = CreateProduct(
            name=name,
            description=description,
            category=category,
            price=price,
            quantity_in_stock=quantity_in_stock,
            in_stock=in_stock,
            img_product_url=img_product_url
        )
        result = self.service.create_products(params)
        print(result)

        self.db.commit.assert_called_once()
        self.db.execute.assert_called()

    @allure.title("Service Products -> Produto existente")
    @allure.id("UT-01")
    def test_ut_01_prod(self):
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "id": 1,
            "name": "Makeup_01",
            "description": "Glossy Effect",
            "category": "Makeup",
            "price": 120.00,
            "quantity_in_stock": 4,
            "in_stock": True,
            "img_product_url": "https://.."
        }
        self.service.get_product_by_id(1)
        self.db.execute.assert_called_once()

    @allure.title("Service Products -> Produto inexistente")
    @allure.id("UT-02")
    def test_ut_02_prod(self):
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "message": "The product ID does not exists"
        }
        self.service.get_product_by_id(1)
        self.db.execute.assert_called_once()

    @allure.title("Service Products -> Redução de estoque valida")
    @allure.id("UT-03")
    def test_ut_03_prod(self):
        self.db.execute.return_value.fetchone.return_value = (10,)
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "name": "Makeup_01",
            "quantity_in_stock": 4,
            "in_stock": True
        }
        self.service.reduce_stock(id_product=1, quantity_reduced=ReduceStockOfProduct(quantity_in_stock=6))
        self.db.execute.assert_called()
        self.db.commit.assert_called()


    @allure.title("Service Products -> Redução igual ao estoque disponível")
    @allure.id("UT-04")
    def test_ut_04_prod(self):
        self.db.execute.return_value.fetchone.return_value = (10,)
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "name": "Makeup_01",
            "quantity_in_stock": 0,
            "in_stock": False
        }
        results = self.service.reduce_stock(id_product=1, quantity_reduced=ReduceStockOfProduct(quantity_in_stock=10))
        self.db.execute.assert_called()
        self.db.commit.assert_called()

    @allure.title("Service Products -> Redução superior ao estoque")
    @allure.id("UT-05")
    def test_ut_05_prod(self):
        self.db.execute.return_value.fetchone.return_value = (2,)

        with pytest.raises(HTTPException) as e:
            self.service.reduce_stock(id_product=1, quantity_reduced=ReduceStockOfProduct(quantity_in_stock=3))
        assert e.value.detail == "The quantity is greater than the amount in stock"

        self.db.execute.assert_called()
        self.db.commit.assert_not_called()
