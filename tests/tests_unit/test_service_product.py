from unittest.mock import Mock

from schemas.schema_product import CreateProduct
from services.service_product import ServiceProducts


class TestServiceProduct:
    def test_create_new_product(self, ):
        db = Mock()
        db.execute.return_value.mappings.return_value.first.return_value = {
            "id": 1,
            "name": "Mascara",
            "description": "Gives you more powerfull",
            "category": "Makeup",
            "price": 39.99,
            "quantity_in_stock": 12,
            "in_stock": True,
            "img_product_url": "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"

        }
        product = CreateProduct(
            name="Mascara",
            description="Gives you more powerfull",
            category="Makeup",
            price=39.99,
            quantity_in_stock=12,
            in_stock=True,
            img_product_url="https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
        )
        service = ServiceProducts(db)
        result = service.create_products(product)

        assert result["id"] == 1
        assert result["name"] == "Mascara"
        assert result["description"] == "Gives you more powerfull"
        assert result["category"] == "Makeup"
        assert result["price"] == 39.99
        assert result["quantity_in_stock"] == 12
        assert result["in_stock"] == True
        assert result["img_product_url"] == "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"

        db.execute.assert_called_once()
        db.commit.assert_called_once()
