from fastapi.params import Depends
from sqlalchemy.orm import Session

from database import get_connection
from routes.route_user import oauth2_bearer
from schemas.schema_product import CreateProduct, ReduceStockOfProduct
from services.service_product import ServiceProducts
from services.service_user import ServiceUser
from fastapi import APIRouter, status

router = APIRouter(tags=["Products Collection"])


@router.get("/products", status_code=status.HTTP_200_OK)
def get_products(db: Session = Depends(get_connection)):
    service = ServiceProducts(db)
    return service.get_products()


@router.get("/products/{id_product}", status_code=status.HTTP_200_OK)
def get_products_by_id(id_product: int, db: Session = Depends(get_connection)):
    service = ServiceProducts(db)
    return service.get_product_by_id(id_product)


@router.post("/products/new-product", status_code=status.HTTP_201_CREATED)
def create_new_product(product: CreateProduct, db: Session = Depends(get_connection),
                       # token: str = Depends(oauth2_bearer)
                       ):
    service = ServiceProducts(db)
    service_user = ServiceUser(db)
    # service_user.validate_token(token)
    return service.create_products(product)


@router.put("/products/{id_product}",status_code=status.HTTP_201_CREATED)
def put_new_product(id_product: int, new_product: CreateProduct, db: Session = Depends(get_connection),
                    # token: str = Depends(oauth2_bearer)
                    ):
    service = ServiceProducts(db)
    service_user = ServiceUser(db)
    # service_user.validate_token(token)
    return service.put_product(id_product, new_product)


@router.delete("/products/{id_product}", status_code=status.HTTP_200_OK)
def delete_products(id_product: int, db: Session = Depends(get_connection),  # token: str = Depends(oauth2_bearer)
                    ):
    service = ServiceProducts(db)
    service_user = ServiceUser(db)
    #     service_user.validate_token(token)
    return service.delete_product(id_product)


@router.put("/products/{id_product}/reduce-stock", status_code=status.HTTP_201_CREATED)
def put_new_stock(id_product: int, new_stock: ReduceStockOfProduct, db: Session = Depends(get_connection),
                  # token: str = Depends(oauth2_bearer)
                  ):
    service = ServiceProducts(db)
    service_user = ServiceUser(db)
    #     service_user.validate_token(token)
    return service.reduce_stock(id_product, new_stock)
