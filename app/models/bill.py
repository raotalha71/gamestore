from sqlalchemy import Column, DateTime, DECIMAL, Integer, String
from sqlalchemy.sql import func

from app.models.base import Base


class Bill(Base):
    __tablename__ = "tblBill"

    bill_id = Column("Bill_ID", Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column("UserID", String(50), nullable=False)
    sell_date = Column("SellDate", String(50), nullable=False)
    total_amt = Column("TotalAmt", DECIMAL(18, 2), nullable=False)


class BillLog(Base):
    __tablename__ = "tblBillLog"

    log_id = Column("LogID", Integer, primary_key=True, index=True, autoincrement=True)
    bill_id = Column("Bill_ID", Integer, nullable=False)
    user_id = Column("UserID", String(50), nullable=False)
    sell_date = Column("SellDate", String(50), nullable=False)
    total_amt = Column("TotalAmt", DECIMAL(18, 2), nullable=False)
    action_type = Column("ActionType", String(10), nullable=False)
    action_time = Column("ActionTime", DateTime, nullable=False, server_default=func.now())
