from pydantic import BaseModel, Field


class CreateCart(BaseModel):
    id: int | None = None,
    id_user: int | None = None
    items: list[CartItem] = Field(default_factory=list)
    total_value: float = 0

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id_user": "null",
                    "items": []
                }
            ]
        }
    }


class CartItemCreate(BaseModel):
    id_product: int
    quantity: int = Field(gt=0)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id_product": "null",
                    "quantity": 1
                }
            ]
        }
    }



class CartItem(BaseModel):
    id_product: int
    quantity: int
    unit_price: float
    subtotal: float

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id_product": "null",
                    "quantity": 1,
                    "unit_price": 39.99,
                    "subtotal": 39.99
                }
            ]
        }
    }



carts = []
