from fastapi import FastAPI

from routes.route_cart import router as router_cart
from models.model_product import Products
from models.model_user import Users
from models.model_cart import Cart, CartItem
from models.model_payment import Order, Payment
from database import engine, Base
from routes.route_product import router as router_product
from routes.route_user import router as router_user
from routes.route_payment import router as router_payment
from routes.route_order import router as router_order

app = FastAPI()

app.include_router(router_product)
app.include_router(router_user)
app.include_router(router_cart)
app.include_router(router_payment)
app.include_router(router_order)

Base.metadata.create_all(bind=engine)


# Verifying the health of API
@app.get("/")
async def health():
    return {
        "message": "Everything is ok!"
    }
