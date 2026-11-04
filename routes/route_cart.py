from itertools import product
from schemas.schema_cart import CreateCart, CartItemCreate, CartItem
from fastapi import APIRouter

from services.service_cart import ServiceCart

router = APIRouter(tags=["Carts Collection"])
service = ServiceCart()
@router.post("/cart/new-cart")
def create_cart(id_user:int):
    return service.create_cart(id_user)

@router.post("/cart/{id_cart}/items")
def add_new_items_to_cart(id_cart: int, item: CartItemCreate):
    return service.add_items_to_cart(id_cart, item)

@router.get("/cart/{id_cart}")
def get_unique_cart_by_id(id_cart:int):
    return service.get_cart_by_id(id_cart)

@router.get("/carts")
def get_all_carts():
    return service.get_all_carts()