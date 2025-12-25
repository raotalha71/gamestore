from sqlalchemy import Column, DateTime, Integer, String
from sqlalchemy.sql import func

from app.models.base import Base


class Category(Base):
    __tablename__ = "tblCategory"

    cat_id = Column("CatID", Integer, primary_key=True, index=True, autoincrement=True)
    category_name = Column("CategoryName", String(50), nullable=False, unique=True, index=True)
    category_desc = Column("CategoryDesc", String(50), nullable=False)


class CategoryLog(Base):
    __tablename__ = "tblCategoryLog"

    log_id = Column("LogID", Integer, primary_key=True, index=True, autoincrement=True)
    cat_id = Column("CatID", Integer, nullable=False)
    category_name = Column("CategoryName", String(50), nullable=False)
    category_desc = Column("CategoryDesc", String(50), nullable=False)
    old_category_name = Column("OldCategoryName", String(50))
    old_category_desc = Column("OldCategoryDesc", String(50))
    action_type = Column("ActionType", String(10), nullable=False)
    action_time = Column("ActionTime", DateTime, nullable=False, server_default=func.now())
