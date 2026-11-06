import random
from random import randint

from fastapi import HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text

from schemas.schema_product import CreateProduct


class ServiceProducts:
    def __init__(self, db: Session):
        self.db = db

    def get_products(self):
        qry = text(
            """SELECT * FROM products"""
        )
        result = self.db.execute(qry)
        return result.mappings().all()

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
        results = self.db.execute(qry, params)

        new_product = results.mappings().first()

        self.db.commit()
        return new_product
