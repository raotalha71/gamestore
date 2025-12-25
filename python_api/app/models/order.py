from sqlalchemy import Column, DateTime, DECIMAL, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import Base


class Order(Base):
    __tablename__ = "tblOrder"

    order_id = Column("OrderID", Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column("UserID", Integer, ForeignKey("tblUser.UserID"), nullable=False, index=True)
    status = Column("Status", String(20), nullable=False, default="Pending", server_default="Pending")
    payment_method = Column("PaymentMethod", String(20), nullable=False)
    payment_status = Column("PaymentStatus", String(20), nullable=False, default="Pending", server_default="Pending")
    total_amount = Column("TotalAmount", DECIMAL(10, 2), nullable=False)
    created_at = Column("CreatedAt", DateTime, nullable=False, server_default=func.now())
    updated_at = Column("UpdatedAt", DateTime, nullable=False, server_default=func.now(), server_onupdate=func.now())

    user = relationship("User", backref="orders")
    items = relationship("OrderItem", cascade="all, delete-orphan", back_populates="order")


class OrderItem(Base):
    __tablename__ = "tblOrderItem"

    order_item_id = Column("OrderItemID", Integer, primary_key=True, index=True, autoincrement=True)
    order_id = Column("OrderID", Integer, ForeignKey("tblOrder.OrderID"), nullable=False, index=True)
    product_id = Column("ProductID", Integer, ForeignKey("tblProduct.ProdID"), nullable=False, index=True)
    quantity = Column("Quantity", Integer, nullable=False)
    unit_price = Column("UnitPrice", DECIMAL(10, 2), nullable=False)
    token_price = Column("TokenPrice", Integer, nullable=True)

    order = relationship("Order", back_populates="items")
    product = relationship("Product")
