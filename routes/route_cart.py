from itertools import product
from models.model_cart import CreateCart
from services.service_cart import ServiceCart
from fastapi import APIRouter

router = APIRouter()
service = ServiceCart()
@router.post("/carts/new-cart")
def create_cart(cart: CreateCart):
    return service.create_cart(cart)

@router.get("/carts")
def get_all_carts():
    return service.get_all_carts()