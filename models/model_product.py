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
    img_product_url: str


    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Mascara",
                    "description": "Gives you more powerfull",
                    "category": "Makeup",
                    "price": 39.99,
                    "quantity_in_stock": 12,
                    "in_stock": True,
                    "img_product_url": "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
                }
            ]
        }
    }

# Because is an local system, all products will be stored in "products" array
products = []
