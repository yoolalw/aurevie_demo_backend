from unittest.mock import MagicMock

from schemas.schema_cart import CartItemCreate
from services.service_cart import ServiceCarts
from services.service_product import ServiceProducts


class TestServiceCarts:
    def setup_method(self):
        self.db = MagicMock()
        self.service = ServiceCarts(self.db)

    def test_ut_06_cart(self):
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "id_user": 1,
            "total_value": 0
        }
        self.service.post_new_cart(1)
        self.db.execute.assert_called()
        self.db.commit.assert_called()

    def test_ut_07_cart(self):
        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "detail": "User ID doesnt exists."
        }
        self.service.post_new_cart(1)
        self.db.execute.assert_called()

    def test_ut_08_cart(self):
        result_fetchone_object_price = MagicMock()
        result_fetchone_object_price.execute.return_value.fetchone.return_value = (129.99,)
        result_fetchone_object_in_stock = MagicMock()
        result_fetchone_object_in_stock.execute.return_value.fetchone.return_value = (True,)
        result_finding_item_in_cart = MagicMock()
        result_finding_item_in_cart.execute.return_value.mappings.return_value.first.return_value = None

        self.db.execute.return_value.mappings.return_value.first.return_value = {
            "message": "Product added successfully",
            "product": {"id_product": 1,
                        "id_cart": 1,
                        "quantity": 3,
                        "unit_price": 129.99,
                        "subtotal": 389.97
                        }
        }
        self.db.side_effect = [
            result_fetchone_object_price,
            result_fetchone_object_in_stock,
            result_finding_item_in_cart,
        ]

        self.service.create_new_cart_item(cart_item_create=CartItemCreate(id_product=1, quantity=3), id_cart=1)
        self.db.execute.assert_called()
        self.db.commit.assert_called()

    def test_ut_09_cart(self):
        result_fetchone_object_price = MagicMock()
        result_fetchone_object_price.execute.return_value.fetchone.return_value = (129.99,)
        result_fetchone_object_in_stock = MagicMock()
        result_fetchone_object_in_stock.execute.return_value.fetchone.return_value = (True,)
        result_finding_item_in_cart = MagicMock()
        result_finding_item_in_cart.execute.return_value.mappings.return_value.first.return_value = {""}
