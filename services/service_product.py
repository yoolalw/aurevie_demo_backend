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
