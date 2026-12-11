from itertools import product

from sqlalchemy.orm import Session

from database import get_connection
from schemas.schema_cart import CreateCart, CartItemCreate, CartItem
from fastapi import APIRouter, Depends, status
from models.model_cart import Cart, CartItem
from services.service_cart import ServiceCarts
from services.service_cart_item import ServiceCartItem

router = APIRouter(tags=["Carts Collection"])


@router.get("/carts", status_code=status.HTTP_200_OK)
def get_all_carts(db: Session = Depends(get_connection)):
    service = ServiceCarts(db)
    return service.get_all_carts()


@router.post("/carts/new-cart", status_code=status.HTTP_201_CREATED)
def create_new_cart(id_user: int, db: Session = Depends(get_connection)):
    service = ServiceCarts(db)
    return service.post_new_cart(id_user=id_user)


@router.get("/cart/{id_cart}", status_code=status.HTTP_200_OK)
def get_cart_by_id(id_cart: int, db: Session = Depends(get_connection)):
    service = ServiceCarts(db)
    return service.get_cart_with_features(id_cart)


@router.post("/cart/new-product", status_code=status.HTTP_201_CREATED)
def create_new_cart_item(cart_item_create: CartItemCreate, id_cart: int, db: Session = Depends(get_connection)):
    service = ServiceCarts(db)
    return service.create_new_cart_item(cart_item_create, id_cart)


@router.get("/cart/{id_cart}/items", status_code=status.HTTP_200_OK)
def get_all_cart_items(id_cart: int, db: Session = Depends(get_connection)):
    service = ServiceCartItem(db)
    return service.get_all_cart_items(id_cart)


@router.delete("/cart/{id_cart}/items", status_code=status.HTTP_200_OK)
def delete_cart_item(id_cart_item: int, db: Session = Depends(get_connection)):
    service = ServiceCartItem(db)
    return service.delete_cart_item(id_cart_item)


@router.delete("/cart/{id_cart}", status_code=status.HTTP_200_OK)
def delete_cart(id_cart: int, db: Session = Depends(get_connection)):
    service = ServiceCarts(db)
    service.delete_cart(id_cart)
