import random
from random import randint

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from schemas.schema_product import CreateProduct, products


class ServiceProducts:
    def __init__(self, db: Session):
        self.db = db

    def get_products(self):
        return self.db.query(CreateProduct).all()

    def randint(min=0, max=100):
        a = random.randint(min, max)
        return a

    def create_product(self, product: CreateProduct):
        try:
            product.id = randint(1, 100)
            products.append(product)
            return {"product": product, "id": product.id}
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect type")

    def get_products_by_id(self, id_product: int):
        try:
            for prod in products:
                if id_product == prod.id:
                    return {"product": prod}
            return {"message": "The product doesnt exists"}
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))

    def put_product(self, id_product: int, product: CreateProduct):
        try:
            ind = None
            for i, prod in enumerate(products):
                if prod.id == id_product:
                    ind = i
                    break
            if ind is not None:
                products[ind] = product
                products[ind].id = id_product
                return {"product": product, "message": "The product has been changed!"}
            return {"message": "The product doesnt exists."}
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def delete_product(self, id_product: int):
        try:
            for prod in products:
                if id_product == prod.id:
                    products.remove(prod)
                    return {"message": "The product has been deleted."}
            return {"message": "The product doesnt exists"}
        except Exception as e:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
