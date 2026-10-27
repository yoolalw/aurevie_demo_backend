from pydantic import BaseModel


# This class is the schema for the creation of products in system, including all the properties necessary for the creation.
class CreateProduct(BaseModel):
    id: int | None = None
    name: str
    description: str | None = None
    category: str
    price: float
    quantity_in_stock: int
    in_stock: bool

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Mascara",
                    "description": "Gives you more powerfull",
                    "category": "Cosmetics",
                    "price": 39.99,
                    "quantity_in_stock": 12,
                    "in_stock": True
                }
            ]
        }
    }


# Because is an local system, all products will be stored in "products" array
products = []
