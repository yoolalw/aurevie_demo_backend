import random

from fastapi import HTTPException, status
from models.model_cart import CreateCart, carts
from models.model_product import products
from models.model_user import users


class ServiceCart:
    def create_cart(self, cart: CreateCart):
        try:
            prod = None
            for u in users:
                if cart.id_user != u.id:
                    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
                else:
                    print(u)
                    break

            product = next((p for p in products if p.id == cart.id_product), None)
            if product is None:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Produto nao encontrado.")

            # 3. Verificar a quantidade
            if cart.total_quantity <= 0:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="A quantidade deve ser maior que zero"
                )

            # cart.total_value = prod
            cart.id = random.randint(1, 100)
            cart.total_value = product.price * cart.total_quantity
            carts.append(cart)
            return {"cart": cart}
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def get_all_carts(self):
        return carts

    def get_cart_by_id_and_get_their_products(self, id_cart: int):
        cart = next((c for c in carts if c.id == id_cart), None)
        if cart is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, detail="Carrinho não encontrado.")

        
