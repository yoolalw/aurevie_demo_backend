from enum import Enum

from pydantic import BaseModel

class StatusOrder(Enum):
    IN_PROGRESS = 1
    PAID = 2
    CANCELLED = 3

class OrderModel(BaseModel):
    id_order: int | None=None
    id_cart_item: int
    id_user: int
    status: StatusOrder
    quantity_items: int | None=None
    total_value: float | None=None

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id_cart_item" :1,
                    "id_user":1,
                    "status": 1
                }
            ]
        }
    }

class ChangeStatusOrder(BaseModel):
    new_status: StatusOrder