from time import daylight

from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session
from sqlalchemy.sql.expression import text

from schemas.schema_order import StatusOrder, ChangeStatusOrder
from schemas.schema_payment import PaymentModel, StatusPayment
from services.service_order import ServiceOrder
from services.service_product import ServiceProducts


class ServicePayment:
    def __init__(self, db: Session):
        self.db = db

    def pay_an_order(self, id_order: int, data_payment: PaymentModel):
        qry_get_status_and_total_to_pay = text("""
            SELECT total_value, status
            FROM orders
            WHERE id_order = :id_order
        """)
        qry_realizing_the_payment = text(
            """
            INSERT INTO payment (id_order, payment_method, value_to_pay, paid_amount, status_payment)
            VALUES (:id_order, :payment_method, :value_to_pay, :paid_amount, :status_payment)
            RETURNING *
            """
        )
        try:
            service_product = ServiceProducts(self.db)
            service_order = ServiceOrder(self.db)
            results_get_total_and_status = self.db.execute(qry_get_status_and_total_to_pay,
                                                           params={"id_order": id_order}).fetchone()
            if results_get_total_and_status is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Order ID doesnt exists")
            total_value, status_order = results_get_total_and_status[0], results_get_total_and_status[1]
            status_payment_approved = StatusPayment.APPROVED

            results_realizing_the_payment = self.db.execute(qry_realizing_the_payment, params={"id_order": id_order,
                                                                                               "payment_method": data_payment.payment_method,
                                                                                               "value_to_pay": total_value,
                                                                                               "paid_amount": data_payment.paid_amount,
                                                                                               "status_payment": status_payment_approved}).mappings().first()
            if data_payment.paid_amount != total_value:
                status_payment_reproved = StatusPayment.REPROVED
                raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED,
                                    detail="The paid amount are not equal the value to pay required. Try again.")

            if status_payment_approved:
                status_order_paid = StatusOrder.PAID
                service_order.changing_status_order(id_order, status_order_paid)


            return {"message": "Payment successful!",
                    "data": {"id_order": id_order,
                             "payment_method":
                                 results_realizing_the_payment[
                                     "payment_method"],
                             "paid_amount":
                                 results_realizing_the_payment[
                                     "paid_amount"],
                             "status_payment":
                                 results_realizing_the_payment[
                                     "status_payment"]}}

        except SQLAlchemyError as e:
            raise Exception(e)
