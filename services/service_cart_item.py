from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from schemas.schema_cart import CartItemCreate


class ServiceCartItem:
    def __init__(self, db: Session):
        self.db = db

    def get_all_cart_items(self, id_cart: int):
        query_find_cart = text(
            """
            SELECT id
            FROM carts
            WHERE id = :id_cart
            """
        )
        query_select = text("""
            SELECT id_product, quantity, unit_price, subtotal
            FROM cart_items
            WHERE id_cart = :id_cart
        """)
        try:
            results_find_cart = self.db.execute(query_find_cart, params={"id_cart": id_cart}).mappings().first()
            if results_find_cart is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The Cart ID doesnt exists")

            results_select = self.db.execute(query_select, params={"id_cart": id_cart}).mappings().all()
            if len(results_select) == 0 :
                return {"message": "The cart is empty."}
            return results_select

        except SQLAlchemyError as e:
            raise Exception(e)
