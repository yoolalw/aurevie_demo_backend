from enum import Enum

from pydantic import BaseModel


class StatusPayment(Enum):
    REPROVED = 0
    APPROVED = 1


class PaymentMethod(Enum):
    PIX = 1


class PaymentModel(BaseModel):
    id_payment: int | None = None
    id_order: int | None = None
    payment_method: PaymentMethod
    value_to_pay: float | None = None
    paid_amount: float
    status_payment: StatusPayment | None = None

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "payment_method": 1,

                    "paid_amount": 100,

                }
            ]

        }
    }
