
from sqlalchemy import Column, Integer, String, Float, Boolean, create_engine, MetaData, Table, DDL, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

from database import Base


class Products(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, unique=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String)
    category = Column(String)
    price = Column(Float, nullable=False)
    quantity_in_stock = Column(Integer)
    in_stock = Column(Boolean)
    img_product_url = Column(String)

