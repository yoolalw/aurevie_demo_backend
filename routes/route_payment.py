from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_connection
from schemas.schema_order import OrderModel
from schemas.schema_payment import PaymentModel
from services.service_order import ServiceOrder
from services.service_payment import ServicePayment

router = APIRouter(tags=["Payment Collection"])


@router.get("/orders")
def get_all_orders(db: Session = Depends(get_connection)):
    service = ServiceOrder(db)
    return service.get_all_orders()


@router.post("/orders/new-order")
def post_new_order(order_data: OrderModel, db: Session = Depends(get_connection)):
    service = ServiceOrder(db)
    return service.create_new_orders(order_data)


@router.post("/payment")
def pay_an_order(id_order: int, data_payment: PaymentModel, db: Session = Depends(get_connection)):
    service = ServicePayment(db)
    return service.pay_an_order(id_order, data_payment)
