from fastapi.params import Depends
from sqlalchemy.orm import Session

from database import get_connection
from schemas.schema_product import CreateProduct, ReduceStockOfProduct
from services.service_product import ServiceProducts
from fastapi import APIRouter

router = APIRouter(tags=["Products Collection"])


#
# # Get products by ID
# @router.get("/products/{id_product}")
# async def get_product_from_id(id_product: int):
#     return service.get_products_by_id(id_product)
#
#
# # Post new products in API
# @router.post("/products/new-product")
# async def post_new_products(product: CreateProduct):
#     return service.create_product(product)
#

# Get all created products
@router.get("/products")
def get_products(db: Session = Depends(get_connection)):
    service = ServiceProducts(db)
    return service.get_products()


@router.get("/products/{id_product}")
def get_products_by_id(id_product: int, db: Session = Depends(get_connection)):
    service = ServiceProducts(db)
    return service.get_product_by_id(id_product)


@router.post("/products/new-product")
def create_new_product(product: CreateProduct, db: Session = Depends(get_connection)):
    service = ServiceProducts(db)
    return service.create_products(product)

@router.put("/products/{id_product}")
def put_new_product(id_product: int, new_product: CreateProduct, db: Session = Depends(get_connection)):
    service = ServiceProducts(db)
    return service.put_product(id_product, new_product)

@router.delete("/products/{id_product}")
def delete_products(id_product:int, db:Session = Depends(get_connection)):
    service = ServiceProducts(db)
    return service.delete_product(id_product)

@router.put("/products/{id_product}/reduce-stock")
def put_new_stock(id_product:int, new_stock:ReduceStockOfProduct, db:Session=Depends(get_connection)):
    service = ServiceProducts(db)
    return service.reduce_stock(id_product, new_stock)

# # Put new products data in a product ID
# @router.put("/products/{id_product}")
# async def put_new_product(id_product: int, product: CreateProduct):
#     return service.put_product(id_product, product)
#
#
# # Delete products by ID
# @router.delete("/products/{id_product}")
# async def delete_products(id_product: int):
#     return service.delete_product(id_product)
