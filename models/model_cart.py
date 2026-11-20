from sqlalchemy import Column, Integer, ARRAY, String, ForeignKey, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.ext.mutable import Mutable, MutableList
from sqlalchemy.orm import relationship
Base = declarative_base()


class Cart(Base):
    __tablename__ = 'carts'
    id = Column(Integer, primary_key=True, index=True, unique=True)
    id_user = Column(Integer, ForeignKey('users.id'))
    items = Column(ARRAY(String), default=list)
    items = relationship('products')
    total_value = Column(Float)


class CartItem(Base):
    __tablename__ = 'cart_items'
    id_product = Column(Integer, ForeignKey('products.id'))
    quantity = Column(Integer)
    unit_price = Column(Float)
    subtotal = Column(Float)

