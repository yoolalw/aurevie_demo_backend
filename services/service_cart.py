from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session


class ServiceCarts:
    def __init__(self, db: Session):
        self.db = db

    def post_new_cart(self, id_user: int):
        qry_insert = text(
            """
            INSERT INTO carts (id_user, total_value)
            VALUES (:id_user, :total_value)
            RETURNING *
            """
        )
        qry_select_find_user = text(
            """
            SELECT id
            FROM users
            WHERE id = :id_user
            """
        )
        try:
            result_find_user = self.db.execute(qry_select_find_user, params={"id_user": id_user}).mappings().first()
            if result_find_user is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str("User ID doesnt exists."))
            results = self.db.execute(qry_insert, params={
                "id_user": id_user,
                "total_value": 0
            })
            self.db.commit()
            return results.mappings().first()
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(e)

    def get_all_carts(self):
        qry_select = text("""
            SELECT * FROM carts
        """)
        try:
            result = self.db.execute(qry_select)
            return result.mappings().all()
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(e)

    def get_cart_by_id(self, id_cart: int):
        qry_select_by_id = text("""
            SELECT *
            FROM carts
            WHERE id = :id_cart           
        """)
        try:
            results = self.db.execute(qry_select_by_id, params={"id_cart": id_cart}).mappings().first()
            if results is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The cart ID doesnt exists")
            return results

        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception(e)

