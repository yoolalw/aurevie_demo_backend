from pydantic import BaseModel


class CreateCart(BaseModel):
    id: int | None = None,
    id_user: int | None = None
    id_product: int | None = None
    total_value: float = 0.0
    total_quantity: int = 0

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id_user": "null",
                    "id_product": "null",
                    "total_quantity": 1
                }
            ]
        }
    }


carts = []
