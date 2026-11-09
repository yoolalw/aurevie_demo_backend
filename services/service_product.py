from sqlalchemy.exc import SQLAlchemyError, OperationalError, NoSuchColumnError
from sqlalchemy.orm import Session
from sqlalchemy import text

from schemas.schema_product import CreateProduct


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
            SELECT id, name, description, price, quantity_in_stock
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
        except SQLAlchemyError as e:
            raise Exception("Internal Error: ", e)

    def put_product(self, id_product: int, new_product: CreateProduct):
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
            result = self.db.execute(qry, params)
            if result.rowcount == 0:
                return {"message": "The product ID does not exists"}
            self.db.commit()
            return {"message": "The product has been updated", "product": params}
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
            results = self.db.execute(qry, {"id_product": id_product})
            if results.rowcount == 0:
                return {"message": "The product ID does not exists"}
            self.db.commit()
            return {"message": "The product has been deleted!"}
        except SQLAlchemyError as e:
            raise Exception("Internal Error:")
