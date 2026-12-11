from pydantic import BaseModel, Field


# This class is the schema for the creation of products in system, including all the properties necessary for the creation.
class CreateProduct(BaseModel):
    id: int | None = None
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    category: str = Field(min_length=1)
    price: float = Field(gt=0)
    quantity_in_stock: int = Field(ge=0)
    in_stock: bool
    img_product_url: str = Field(min_length=1)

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


class ReduceStockOfProduct(BaseModel):
    quantity_in_stock: int = Field(ge=0)


class PutNewProduct(BaseModel):
    name: str = Field(min_length=1)
    description: str = Field(min_length=1)
    price: float = Field(gt=0)
    quantity_in_stock: int = Field(ge=0)
    in_stock: bool
