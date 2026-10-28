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
                    break
            for p in products:
                if cart.id_product == p.id:
                    # prod = p.id
                    print(p)
                    print("oijhdsfioushfoi")
                    break
                else:
                    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

            # cart.total_value = prod
            cart.id = random.randint(1, 100)
            carts.append(cart)
            return {"cart": cart}
        except ValueError as e:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    def get_all_carts(self):
        return carts
