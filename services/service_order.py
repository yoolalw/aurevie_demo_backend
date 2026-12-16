from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from schemas.schema_order import OrderModel, ChangeStatusOrder, StatusOrder


class ServiceOrder:
    def __init__(self, db: Session):
        self.db = db

    def get_all_orders(self):
        qry_select = text("""
            SELECT *
            FROM orders
      """)
        try:
            return self.db.execute(qry_select).mappings().all()
        except SQLAlchemyError as e:
            raise Exception(e)

    def get_order_by_id(self, id_order: int):
        qry_find_order_by_id = text(
            """
            SELECT * 
            FROM orders
            WHERE id_order = :id_order
            """
        )

        try:

            result_find_by_id = self.db.execute(qry_find_order_by_id, params={"id_order": id_order}).mappings().first()
            if result_find_by_id is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Order ID doesnt exists")
            return result_find_by_id
        except SQLAlchemyError as e:
            raise Exception(e)

    def create_new_orders(self, order_data: OrderModel):
        qry_insert = text(
            """
            INSERT INTO orders (id_cart_item, id_user, status, quantity_items, total_value)
            VALUES (:id_cart_item, :id_user, :status, :quantity_items, :total_value)
            RETURNING *
            """
        )

        qry_select_subtotal_from_id_cart_item = text(
            """
            SELECT subtotal, quantity
            FROM cart_items
            WHERE id_cart_item = :id_cart_item
            """
        )
        qry_verify_existence_of_user = text(
            """
            SELECT id
            FROM users
            WHERE id = :id_user
            """
        )
        try:
            result_subtotal_query = self.db.execute(qry_select_subtotal_from_id_cart_item,
                                                    params={"id_cart_item": order_data.id_cart_item}).fetchone()
            if result_subtotal_query is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Cart Item ID doesnt exists")
            subtotal = result_subtotal_query[0]
            quantity_items = result_subtotal_query[1]

            result_qry_find_user = self.db.execute(qry_verify_existence_of_user,
                                                   params={"id_user": order_data.id_user}).mappings().first()
            if result_qry_find_user is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                                    detail="The User ID doesnt exists")

            result_insert = self.db.execute(qry_insert, params={"id_cart_item": order_data.id_cart_item,
                                                                "id_user": order_data.id_user,
                                                                "status": order_data.status,
                                                                "quantity_items": quantity_items,
                                                                "total_value": subtotal}).mappings().first()
            self.db.commit()
            return result_insert
        except SQLAlchemyError as e:
            raise Exception(e)

    def changing_status_order(self, id_order: int, new_status: StatusOrder):
        qry_finding_and_updating_order_status = text(
            """
            UPDATE orders
            SET status = :new_status
            WHERE id_order = :id_order
            RETURNING *
            """
        )
        try:
            result_finding_status = self.db.execute(qry_finding_and_updating_order_status, params={"id_order": id_order,
                                                                                                   "new_status": new_status}).mappings().first()
            if result_finding_status is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Order ID doesnt exists")

            self.db.commit()
            return result_finding_status
        except SQLAlchemyError as e:
            raise Exception(e)

    def closing_order(self, id_order: int):
        qry_closing_order = text("""
            DELETE FROM orders
            WHERE id_order = :id_order
        """)
        try:
            result_closing = self.db.execute(qry_closing_order, params={"id_order": id_order})
            if result_closing.rowcount == 0:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Order ID doesnt exists")

            self.db.commit()
            return {"message": "The order has been closed."}

        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(e)

    def cancel_order(self, id_order: int):
        qry_cancel_order = text("""
            UPDATE orders
            SET status = :status_order
            WHERE id_order = :id_order
            RETURNING *
        """)
        try:
            status_canceled = StatusOrder.CANCELLED
            results_change_status = self.db.execute(qry_cancel_order, params={"id_order": id_order,
                                                                              "status_order": status_canceled}).mappings().first()
            if results_change_status is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Order ID doesnt exists")
            return {"message": "The order status has been changed", "order": results_change_status}
        except SQLAlchemyError as e:
            raise Exception(e)
