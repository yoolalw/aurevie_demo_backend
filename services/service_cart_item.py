from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

class ServiceCartItem:
    def __init__(self, db: Session):
        self.db = db

    def create_cart_item(self, ):
