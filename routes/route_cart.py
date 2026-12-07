from itertools import product

from sqlalchemy.orm import Session

from database import get_connection
from schemas.schema_cart import CreateCart, CartItemCreate, CartItem
from fastapi import APIRouter, Depends
from models.model_cart import Cart, CartItem
from services.service_cart import ServiceCarts

router = APIRouter(tags=["Carts Collection"])


@router.get("/carts")
def get_all_carts(db: Session = Depends(get_connection)):
    service = ServiceCarts(db)
    return service.get_all_carts()


@router.post("/carts/new-cart")
def create_new_cart(id_user: int, db: Session = Depends(get_connection)):
    service = ServiceCarts(db)
    return service.post_new_cart(id_user=id_user)


@router.get("/cart/{id_cart}")
def get_cart_by_id(id_cart: int, db: Session = Depends(get_connection)):
    service = ServiceCarts(db)
    return service.get_cart_by_id(id_cart)

# @router.post("/cart/new-cart")
# def create_cart(id_user:int):
#     return service.create_cart(id_user)
#
# @router.post("/cart/{id_cart}/items")
# def add_new_items_to_cart(id_cart: int, item: CartItemCreate):
#     return service.add_items_to_cart(id_cart, item)
#
# @router.get("/cart/{id_cart}")
# def get_unique_cart_by_id(id_cart:int):
#     return service.get_cart_by_id(id_cart)
#
# @router.get("/carts")
# def get_all_carts():
#     return service.get_all_carts()
