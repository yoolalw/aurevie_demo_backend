from cryptography.hazmat.asn1.asn1 import NoneType
from fastapi import HTTPException, status
from pydantic import ValidationError

from sqlalchemy.exc import SQLAlchemyError, OperationalError, NoSuchColumnError
from sqlalchemy.orm import Session
from sqlalchemy import text

from schemas.schema_product import CreateProduct, ReduceStockOfProduct, PutNewProduct


def ProductNotFound(Exception):
    pass


class ServiceProducts:
    def __init__(self, db: Session):
        self.db = db

    def get_products(self):
        qry = text(
            """SELECT * FROM products"""
        )
        try:
            result = self.db.execute(qry)
            return result.mappings().all()
        except SQLAlchemyError as e:
            raise Exception("Internal Error: ", e)

    def get_product_by_id(self, id_product: int):
        qry = text(
            """
            SELECT id, name, description, price, quantity_in_stock, img_product_url
            FROM products
            WHERE id = :id_product
            """
        )
        try:
            result = self.db.execute(qry, {"id_product": id_product})
            expected = result.mappings().first()
            if expected is None:
                return {"message": "The product ID does not exists"}
            return expected
        except SQLAlchemyError as e:
            raise Exception("Internal Error: ", e)

    def create_products(self, product: CreateProduct):
        qry = text(
            """
            INSERT INTO products (name, description, category, price, quantity_in_stock, in_stock, img_product_url)
            VALUES (:name, :description, :category, :price, :quantity_in_stock, :in_stock, :img_product_url)
            RETURNING *
            """
        )
        params = {
            "name": product.name,
            "description": product.description,
            "category": product.category,
            "price": product.price,
            "quantity_in_stock": product.quantity_in_stock,
            "in_stock": product.in_stock,
            "img_product_url": product.img_product_url
        }
        try:
            results = self.db.execute(qry, params)
            new_product = results.mappings().first()

            self.db.commit()
            return new_product
        except ValidationError as e:
            self.db.rollback()
            raise ValidationError("Incorrect types: ", e)
        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception("Internal Error: ", e)

    def put_product(self, id_product: int, new_product: PutNewProduct):
        qry = text(
            """
            UPDATE products
            SET name = :name, description = :description, price = :price, quantity_in_stock = :quantity_in_stock, in_stock = :in_stock
            WHERE id = :id_product
            """
        )
        params = {
            "id_product": id_product,
            "name": new_product.name,
            "description": new_product.description,
            "price": new_product.price,
            "quantity_in_stock": new_product.quantity_in_stock,
            "in_stock": new_product.in_stock
        }
        try:
            result = self.db.execute(qry, params).mappings().first()
            if result is None:
                raise HTTPException(status_code=404, detail="Product not found")
            self.db.commit()
            return {"message": "The product has been updated", "product": result}
        except SQLAlchemyError as e:
            raise Exception("Internal Error: ", e)

    def delete_product(self, id_product: int):
        qry = text(
            """
            DELETE FROM products
            WHERE id = :id_product
            """
        )
        try:
            results = self.db.execute(qry, {"id_product": id_product}).mappings().first()
            if results is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product ID not found")
            self.db.commit()
            return {"message": "The product has been deleted!"}
        except SQLAlchemyError as e:
            raise Exception("Internal Error:")

    def reduce_stock(self, id_product: int, quantity_reduced: ReduceStockOfProduct):
        qry_update_quantity_in_stock = text(
            """
            UPDATE products
            SET quantity_in_stock = quantity_in_stock - :quantity_reduced
            WHERE id = :id_product
            """
        )
        qry_update_status_in_stock = text(
            """
            UPDATE products
            SET in_stock = FALSE
            WHERE id = :id_product
            """
        )
        qry_verif = text(
            """
            SELECT quantity_in_stock
            FROM products
            WHERE id = :id_product

            """
        )
        param_for_verif = {
            "id_product": id_product,
        }
        params_for_update = {
            "id_product": id_product,
            "quantity_reduced": quantity_reduced.quantity_in_stock
        }
        try:
            result_from_select = self.db.execute(qry_verif, param_for_verif).fetchone()
            if result_from_select is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="The product ID does not exists")
            results_verif = result_from_select[0]
            print(results_verif)


            results_update = self.db.execute(qry_update_quantity_in_stock, params_for_update)

            if results_verif < quantity_reduced.quantity_in_stock:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                                    detail="The quantity is greater than the amount in stock")

            if results_verif - quantity_reduced.quantity_in_stock == 0:
                self.db.execute(qry_update_status_in_stock, param_for_verif)
                self.db.commit()

            self.db.commit()
            finally_result = self.db.execute(text("""
                        SELECT name, quantity_in_stock, in_stock
                        FROM products
                        WHERE id = :id_product
                        """), param_for_verif)
            return finally_result.mappings().first()

        except SQLAlchemyError as e:
            self.db.rollback()
            raise Exception("Internal server error: ", e)
