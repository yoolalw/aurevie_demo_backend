from pydantic import BaseModel


class OrderModel(BaseModel):
    id_order: int | None = None
    id_cart_item: int
    id_user: int
    status: str
    total_value: float

