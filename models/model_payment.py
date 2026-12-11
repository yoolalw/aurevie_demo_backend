from sqlalchemy import Column, Integer, ForeignKey, String, Enum, Float

from database import Base


class Order(Base):
    __tablename__ = "orders"
    id_order = Column(Integer, primary_key=True, unique=True, index=True)
    id_cart_item = Column(Integer, ForeignKey("cart_items.id_cart_item"), nullable=False)
    id_user = Column(Integer, ForeignKey("users.id"), nullable=False)
    status = Column(Enum('IN_PROGRESS', 'PAID', 'CANCELLED', name="status_order"), nullable=False)
    quantity_items = Column(Integer, nullable=False)
    total_value = Column(Float, nullable=False)

class Payment(Base):
    __tablename__ = "payment"
    id_payment = Column(Integer, primary_key=True, unique=True, index=True)
    id_order = Column(Integer, ForeignKey("orders.id_order"))
    payment_method = Column(Enum('PIX', name="payment_method"), nullable=False)
    value_to_pay = Column(Float, nullable=False)
    paid_amount = Column(Float, nullable=False)
    status_payment = Column(Enum("REPROVED", "APPROVED", name="status_payment"), nullable=False)
