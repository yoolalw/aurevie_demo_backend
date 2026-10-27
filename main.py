from fastapi import FastAPI
from routes.route_product import router

app = FastAPI()

app.include_router(router)