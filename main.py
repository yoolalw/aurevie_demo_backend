from fastapi import FastAPI
from routes.route_product import router as router_product
from routes.route_user import router as router_user
from routes.route_cart import router as router_cart
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


origins = [
    "http://127.0.0.1:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(router_product)
app.include_router(router_user)
app.include_router(router_cart)
# Verifying the healthy of API
@app.get("/healthy")
async def healty():
    return {
        "message": "Everything is ok!"
    }


