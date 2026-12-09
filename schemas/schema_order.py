from enum import Enum

from pydantic import BaseModel

class StatusOrder(Enum):
    IN_PROGRESS = 1
    PAID = 2
    CANCELED = 3

class OrderModel(BaseModel):
    id_order: int | None = None
    id_cart_item: int
    id_user: int
    status: StatusOrder
    total_value: float


