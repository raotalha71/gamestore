from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.models.base import Base


class User(Base):
    __tablename__ = "tblUser"

    user_id = Column("UserID", Integer, primary_key=True, index=True, autoincrement=True)
    user_name = Column("UserName", String(50), nullable=False, unique=True, index=True)
    user_age = Column("UserAge", Integer, nullable=False)
    user_phone = Column("UserPhone", String(15), nullable=False)
    user_pass = Column("UserPass", String(50), nullable=False)


class UserLog(Base):
    __tablename__ = "tblUserLog"

    log_id = Column("LogID", Integer, primary_key=True, index=True, autoincrement=True)
    user_name = Column("UserName", String(100), nullable=False)
    user_age = Column("UserAge", Integer, nullable=False)
    user_phone = Column("UserPhone", String(15), nullable=False)
    user_pass = Column("UserPass", String(100), nullable=False)
    old_user_name = Column("OldUserName", String(100))
    old_user_age = Column("OldUserAge", Integer)
    old_user_phone = Column("OldUserPhone", String(15))
    old_user_pass = Column("OldUserPass", String(100))
    action_type = Column("ActionType", String(10), nullable=False)
    action_time = Column("ActionTime", DateTime, nullable=False, server_default=func.now())
