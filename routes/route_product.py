from services.service_product import ServiceProducts
from fastapi import APIRouter
from models.model_product import CreateProduct
from models.model_product import products

router = APIRouter()
service = ServiceProducts()


# Verifying the healthy of API
@router.get("/healthy")
async def healty():
    return {
        "message": "Everythings is ok!"
    }


# Get products by ID
@router.get("/products/{id_product}")
async def get_product_from_id(id_product: int):
    return service.get_products_by_id(id_product)


# Post new products in API
@router.post("/products/new-product")
async def post_new_products(product: CreateProduct):
    return service.create_product(product)


# Get all created products
@router.get("/products")
async def get_products():
    return {
        "products": products
    }


# Put new products data in a product ID
@router.put("/products/{id_product}")
async def put_new_product(id_product: int, product: CreateProduct):
    return service.put_product(id_product, product)


# Delete products by ID
@router.delete("/products/{id_product}")
async def delete_products(id_product: int):
    return service.delete_product(id_product)
