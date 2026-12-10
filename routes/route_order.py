from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_connection
from schemas.schema_order import OrderModel
from schemas.schema_payment import PaymentModel
from services.service_order import ServiceOrder
from services.service_payment import ServicePayment

router = APIRouter(tags=["Order Collection"])


@router.get("/orders", status_code=status.HTTP_200_OK)
def get_all_orders(db: Session = Depends(get_connection)):
    service = ServiceOrder(db)
    return service.get_all_orders()


@router.get("/order/{id_order}", status_code=status.HTTP_200_OK)
def get_order_by_id(id_order: int, db: Session = Depends(get_connection)):
    service = ServiceOrder(db)
    return service.get_order_by_id(id_order)


@router.post("/orders/new-order", status_code=status.HTTP_201_CREATED)
def post_new_order(order_data: OrderModel, db: Session = Depends(get_connection)):
    service = ServiceOrder(db)
    return service.create_new_orders(order_data)


@router.delete("/close-order/{id_order}", status_code=status.HTTP_200_OK)
def close_order(id_order: int, db: Session = Depends(get_connection)):
    service = ServiceOrder(db)
    return service.closing_order(id_order)


@router.patch("/orders/cancel-order/{id_order}")
def cancel_order(id_order: int, db: Session = Depends(get_connection)):
    service = ServiceOrder(db)
    return service.cancel_order(id_order)