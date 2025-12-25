from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.models.base import Base


class Admin(Base):
    __tablename__ = "tblAdmin"

    admin_id = Column("AdminID", String(50), primary_key=True, index=True)
    password = Column("Password", String(50), nullable=False)
    full_name = Column("FullName", String(100), nullable=False)


class AdminLog(Base):
    __tablename__ = "tblAdminLog"

    log_id = Column("LogID", Integer, primary_key=True, index=True, autoincrement=True)
    admin_id = Column("AdminID", String(50), nullable=False)
    password = Column("Password", String(50), nullable=False)
    full_name = Column("FullName", String(100), nullable=False)
    old_password = Column("OldPassword", String(50))
    old_full_name = Column("OldFullName", String(100))
    action_type = Column("ActionType", String(10), nullable=False)
    action_time = Column("ActionTime", DateTime, nullable=False, server_default=func.now())
