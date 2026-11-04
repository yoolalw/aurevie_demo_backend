from sqlalchemy import Column, Integer, ARRAY, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.ext.mutable import Mutable, MutableList

Base = declarative_base()


class Cart(Base):
    __tablename__ = 'carts'
    id = Column(Integer, primary_key=True, index=True)

    items = Column(MutableList.as_mutable(ARRAY(String)), default=list)