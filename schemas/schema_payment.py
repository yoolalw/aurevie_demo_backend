from pydantic import BaseModel

class PaymentModel(BaseModel):
    id_payment: int | None=None
    id_product: int
