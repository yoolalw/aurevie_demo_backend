import random

from fastapi import HTTPException, status

from schemas.schema_cart import CreateCart, carts, CartItem, CartItemCreate
from schemas.schema_product import products
from schemas.schema_user import users


class ServiceCart:
    def create_cart(self, id_user: int):
        user = next((u for u in users if u.id == id_user), None)
        if user is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not founded!")

        cart = CreateCart(
            id=random.randint(1, 100),
            id_user=id_user
        )

        carts.append(cart)
        return {"cart": cart}

    def add_items_to_cart(self, id_cart: int, item: CartItemCreate):
        cart = next((c for c in carts if c.id == id_cart), None)
        if cart is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Cart not founded!")

        product = next((p for p in products if p.id == item.id_product), None)
        if product is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Product not founded")

        existing_item = next((ci for ci in cart.items if ci.id_product == item.id_product), None)
        if existing_item:
            existing_item.quantity += item.quantity
            existing_item.subtotal = (existing_item.unit_price * existing_item.quantity)
            return {"message": "The product already exists in your cart! The quantity has been changed.", "cart": cart}
        else:
            new_item = CartItem(
                id_product=product.id,
                quantity=item.quantity,
                unit_price=product.price,
                subtotal=(product.price * item.quantity)

            )
            cart.items.append(new_item)
            cart.total_value = sum(i.subtotal for i in cart.items)
            return {"cart": cart}

    def get_cart_by_id(self, id_cart: int):
        unique_cart = next((c for c in carts if c.id == id_cart), None)
        if unique_cart is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Cart not founded!")

        return unique_cart

    def get_all_carts(self):
        return carts
