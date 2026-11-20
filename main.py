from fastapi import FastAPI

from database import engine, Base
from routes.route_product import router as router_product
from routes.route_user import router as router_user
from routes.route_cart import router as router_cart
from models.model_product import Products
from models.model_user import Users
app = FastAPI()

app.include_router(router_product)
app.include_router(router_user)
app.include_router(router_cart)

Base.metadata.create_all(bind=engine)


# Verifying the health of API
@app.get("/")
async def health():
    return {
        "message": "Everything is ok!"
    }
