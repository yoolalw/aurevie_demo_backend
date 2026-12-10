from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_connection
from schemas.schema_order import OrderModel
from schemas.schema_payment import PaymentModel
from services.service_order import ServiceOrder
from services.service_payment import ServicePayment

router = APIRouter(tags=["Payment Collection"])


@router.post("/payment/{id_order}", status_code=status.HTTP_200_OK)
def pay_an_order(id_order: int, data_payment: PaymentModel, db: Session = Depends(get_connection)):
    service = ServicePayment(db)
    return service.pay_an_order(id_order, data_payment)
