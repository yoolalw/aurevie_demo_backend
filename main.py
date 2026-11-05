import os

from dotenv import load_dotenv
from fastapi import FastAPI
from sqlalchemy.testing.config import db_url

from routes.route_product import router as router_product
from routes.route_user import router as router_user
from routes.route_cart import router as router_cart
from fastapi_sqlalchemy import DBSessionMiddleware, db
app = FastAPI()
load_dotenv('.env')
app.add_middleware(DBSessionMiddleware, db_url=os.environ['DATABASE_URL'])

app.include_router(router_product)
app.include_router(router_user)
app.include_router(router_cart)


# Verifying the healthy of API
@app.get("/healthy")
async def healty():
    return {
        "message": "Everything is ok!"
    }