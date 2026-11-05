import random
from random import randint

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from schemas.schema_product import CreateProduct


class ServiceProducts:
    def __init__(self, db: Session):
        self.db = db

    def get_products(self):
        return self.db.query(CreateProduct).all()


    def create_product(self, product: CreateProduct):
        try:
            new_product = CreateProduct(name=product.name,
                                        category=product.category,
                                        description=product.description, price=product.price,
                                        quantity_in_stock=product.quantity_in_stock, in_stock=product.in_stock,
                                        img_product_url=product.img_product_url)
            self.db.add(new_product)
            self.db.commit()
            self.db.refresh(new_product)
            return {"product": new_product, "id": new_product.id}

        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Incorrect type")

    def get_products_by_id(self, id_product: int):
        return self.db.query(CreateProduct).filter(CreateProduct.id == id_product).first()

    def put_product(self, id_product: int, product: CreateProduct):
        product_exists = self.db.query(CreateProduct).filter(CreateProduct.id == id_product).first()
        if not product_exists:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="The product doesnt exists")
        product_exists.name = product.name
        product_exists.category = product.category
        product_exists.description = product.description
        product_exists.price = product.price
        product_exists.quantity_in_stock = product.quantity_in_stock
        product_exists.in_stock = product.in_stock
        product_exists.img_product_url = product.img_product_url

        self.db.commit()
        self.db.refresh(product)
        return product

    def delete_product(self, id_product: int):
        product_exists = self.db.query(CreateProduct).filter(CreateProduct.id == id_product).first()
        self.db.delete(product_exists)
        self.db.commit()
        self.db.refresh(id_product)
        return {"message": "Product deleted sucessfuly!"}

