from itertools import product
from models.model_cart import CreateCart, CartItemCreate
from services.service_cart import ServiceCart
from fastapi import APIRouter

router = APIRouter()
service = ServiceCart()
@router.post("/carts/new-cart")
def create_cart(id_user:int):
    return service.create_cart(id_user)

@router.post("/carts/{id_cart}/items")
def add_items_to_cart(id_cart: int, item: CartItemCreate):
    return service.add_item(id_cart, item)

@router.get("/carts")
def get_all_carts():
    return service.get_all_carts()