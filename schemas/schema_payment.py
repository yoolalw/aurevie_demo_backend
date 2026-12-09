from pydantic import BaseModel

class PaymentModel(BaseModel):
    id_payment: int | None=None
    id_order: int
    payment_method: str
    value_to_pay: float
    paid_amount: float
    status_payment: str