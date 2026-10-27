from itertools import count

from fastapi import APIRouter
from models.model_product import CreateProduct
from models.model_product import products

router = APIRouter()


# Verifying the healthy of API
@router.get("/healthy")
async def healty():
    return {
        "message": "Everythings is ok!"
    }


# Get products by ID
@router.get("/products/{id_product}")
async def get_product_from_id(id_product: int):
    for prod in products:
        if id_product == prod.id:
            return {"product": prod}
    return {"message": "The product doesnt exists"}


# Post new products in API
@router.post("/products/new-product")
async def post_new_products(product: CreateProduct):
    id_gen = count(start=1)
    product.id = next(id_gen)
    products.append(product)
    return {"product": product, "id": product.id}


# Get all created products
@router.get("/products")
async def get_products():
    return {
        "products": products
    }


# Put new products data in a product ID
@router.put("/products/{id_product}")
async def put_new_product(id_product: int, product: CreateProduct):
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


# Delete products by ID
@router.delete("/products/{id_product}")
async def delete_products(id_product: int):
    for prod in products:
        if id_product == prod.id:
            products.remove(prod)
            return {"message": "The product has been deleted."}
    return {"message": "The product doesnt exists"}
