def json_healthy_returns():
    return {
        "message": "Everything is ok!"
    }


def load_json_product_creation():
    payload = {
        "name": "LipGlossYourSins",
        "description": "Lip Gloss Red Blood!",
        "category": "Makeup",
        "price": 49.99,
        "quantity_in_stock": 10,
        "in_stock": True
    }
    return payload