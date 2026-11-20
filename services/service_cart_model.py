import random

from fastapi import HTTPException, status
from schemas.schema_cart import CreateCart, carts, CartItemCreate, CartItem
from schemas.schema_product import products
from schemas.schema_user import users


# class ServiceCart:

    # def create_cart(self, cart: CreateCart, id_user: int):
    #     try:
    #         user = next((u for u in users if u.id == id_user), None)
    #         if user is None:
    #             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario não encontrado.")
    #
    #         product = next((p for p in products if p.id == cart.id_product), None)
    #         if product is None:
    #             raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Produto nao encontrado.")
    #
    #         # 3. Verificar a quantidade
    #         if cart.total_quantity <= 0:
    #             raise HTTPException(
    #                 status_code=status.HTTP_400_BAD_REQUEST,
    #                 detail="A quantidade deve ser maior que zero"
    #             )
    #
    #         # cart.total_value = prod
    #         cart.id = random.randint(1, 100)
    #         cart.total_value = product.price * cart.total_quantity
    #         carts.append(cart)
    #         return {"cart": cart}
    #     except ValueError as e:
    #         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    #
    #
    # def create_cart(self, id_user: int):
    #     user = next((u for u in users if u.id == id_user), None)
    #     if user is None:
    #         raise HTTPException(status.HTTP_404_NOT_FOUND, detail="User not found")
    #
    #     cart = CreateCart(
    #         id=random.randint(1, 100),
    #         id_user=id_user
    #     )
    #
    #     carts.append(cart)
    #
    #     return {"cart": cart}
    #
    # def add_item(self, id_cart: int, item: CartItemCreate):
    #     cart = next((c for c in carts if c.id == id_cart), None)
    #     if cart is None:
    #         raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Cart not found")
    #
    #     product = next((p for p in products if p.id == item.id_product), None)
    #     if product is None:
    #         raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Product not found")
    #     existing_item = next((i for i in cart.items
    #                           if i.id_product == item.id_product
    #                           ), None)
    #     if existing_item:
    #         existing_item.quantity += item.quantity
    #         existing_item.subtotal = (existing_item.unit_price * existing_item.quantity)
    #     else:
    #         new_item = CartItem(
    #             id_product=product.id,
    #             quantity=item.quantity,
    #             unit_price=product.price,
    #             subtotal=product.price * item.quantity
    #         )
    #         cart.items.append(new_item)
    #
    #         cart.total_value = sum(i.subtotal for i in cart.items)
    #         return {"cart": cart}
    #
    # def get_all_carts(self):
    #     return carts

    # def get_cart_by_id_and_get_their_products(self, id_cart: int):
    #     cart = next((c for c in carts if c.id == id_cart), None)
    #     if cart is None:
    #         raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Carrinho não encontrado.")
    #     return cart
