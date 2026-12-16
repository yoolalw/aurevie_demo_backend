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
        "in_stock": True,
        "img_product_url": "https://i.pinimg.com/736x/fe/67/0c/fe670c8da0fa491f76010d49aacf37f4.jpg"
    }
    return payload
