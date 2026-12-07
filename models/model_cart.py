from sqlalchemy import Column, Integer, ForeignKey, Float
from database import Base


class Cart(Base):
    __tablename__ = 'carts'
    id = Column(Integer, primary_key=True, index=True, unique=True)
    id_user = Column(Integer, ForeignKey('users.id'))

    total_value = Column(Float, default=0.0)


class CartItem(Base):
    __tablename__ = 'cart_items'
    id_cart_item = Column(Integer, primary_key=True, index=True, unique=True)
    id_product = Column(Integer, ForeignKey('products.id'))
    id_cart = Column(Integer, ForeignKey('carts.id'))
    quantity = Column(Integer)
    unit_price = Column(Float)
    subtotal = Column(Float)
