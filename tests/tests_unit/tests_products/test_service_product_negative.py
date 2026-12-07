from unittest.mock import Mock

import pytest
from fastapi import HTTPException
from pydantic import ValidationError

from schemas.schema_product import CreateProduct, PutNewProduct, ReduceStockOfProduct
from services.service_product import ServiceProducts


class TestServiceProductNegative:
    def test_trying_to_create_product_with_invalid_types(self):
        db = Mock()
        service = ServiceProducts(db)
        with pytest.raises(ValidationError):
            product_with_incorrect_types = CreateProduct(
                name="dfkuhas",
                description="Gives you more powerfull",
                category="Makeup",
                price="sdfhjskl",
                quantity_in_stock=12,
                in_stock=True,
                img_product_url="https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
            )
            service.create_products(product_with_incorrect_types)
        db.execute.assert_not_called()

    def test_trying_to_get_products_with_inexistent_id(self):
        db = Mock()
        db.execute.return_value.mappings.return_value.first.return_value = None
        service = ServiceProducts(db)

        service.get_product_by_id(1)

        db.execute.assert_called_once()

    def test_trying_to_insert_data_in_a_product_with_inexistent_id(self):
        db = Mock()
        db.execute.return_value.mappings.return_value.first.return_value = None
        service = ServiceProducts(db)
        with pytest.raises(HTTPException):
            service.put_product(id_product=1, new_product=PutNewProduct(
                name="Maskara",
                description="Gives you ever more",
                price=29.99,
                quantity_in_stock=0,
                in_stock=False
            ))

        db.execute.assert_called_once()
        db.commit.assert_not_called()

    def test_trying_to_insert_incorrect_type_of_data_in_a_product(self):
        db = Mock()
        db.execute.return_value.mappings.return_value.first.return_value = None
        service = ServiceProducts(db)
        with pytest.raises(ValidationError):
            service.put_product(id_product=1, new_product=PutNewProduct(
                name="Maskara",
                description="Gives you ever more",
                price="djsfklsf",
                quantity_in_stock=0,
                in_stock=False
            ))
        db.execute.assert_not_called()

    def test_delete_with_inexistent_id(self):
        db = Mock()
        db.execute.return_value.mappings.return_value.first.return_value = None
        service = ServiceProducts(db)
        with pytest.raises(HTTPException):
            service.delete_product(1)
        db.execute.assert_called_once()

    def test_reduce_stock_of_inexistent_id(self):
        db = Mock()
        return_qry_verify = Mock()
        return_qry_verify.fetchone.return_value = (None,)
        return_row_count = Mock()
        return_row_count.rowcount = 0
        result_final = Mock()
        result_final.execute.return_value = {
            "message": "The product ID does not exists"
        }
        db.execute.side_effect = [
            return_qry_verify,
            return_row_count,
            result_final
        ]

        service = ServiceProducts(db)
        result = service.reduce_stock(id_product=1, quantity_reduced=ReduceStockOfProduct(quantity_in_stock=1))
        print(result)
        db.execute.assert_called()
        db.commit.assert_not_called()

    def test_reduce_stock_with_low_quantity(self):
        db = Mock()
        return_qry_verify = Mock()
        return_qry_verify.fetchone.return_value = (2,)

        return_rowcount = Mock()
        return_rowcount.return_value = 0

        return_final = Mock()
        return_final.execute.return_value = {
            "message": "The quantity is greater than the amount in stock"
        }

        db.execute.side_effect = [
            return_qry_verify,
            return_rowcount,
            return_final
        ]

        service = ServiceProducts(db)
        results = service.reduce_stock(id_product=1, quantity_reduced=ReduceStockOfProduct(quantity_in_stock=4))
        print(results)
        db.execute.assert_called()
        db.commit.assert_not_called()
