from sqlalchemy import Boolean, Column, DateTime, DECIMAL, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.models.base import Base


class Product(Base):
    __tablename__ = "tblProduct"

    prod_id = Column("ProdID", Integer, primary_key=True, index=True, autoincrement=True)
    prod_name = Column("ProdName", String(50), nullable=False, index=True)
    prod_cat_id = Column("ProdCatID", Integer, ForeignKey("tblCategory.CatID"), nullable=False, index=True)
    prod_price = Column("ProdPrice", DECIMAL(10, 2), nullable=False)
    prod_qty = Column("ProdQty", Integer, nullable=False)
    description = Column("Description", String(255), nullable=True)
    banner_url = Column("BannerUrl", String(255), nullable=True)
    platform = Column("Platform", String(50), nullable=True)
    token_price = Column("TokenPrice", Integer, nullable=True)
    is_featured = Column("IsFeatured", Boolean, nullable=False, default=False, server_default="0")
    is_active = Column("IsActive", Boolean, nullable=False, default=True, server_default="1")

    category = relationship("Category", backref="products")


class ProductLog(Base):
    __tablename__ = "tblProductLog"

    log_id = Column("LogID", Integer, primary_key=True, index=True, autoincrement=True)
    prod_name = Column("ProdName", String(100), nullable=False)
    prod_cat_id = Column("ProdCatID", Integer, nullable=False)
    prod_price = Column("ProdPrice", DECIMAL(10, 2), nullable=False)
    prod_qty = Column("ProdQty", Integer, nullable=False)
    description = Column("Description", String(255))
    banner_url = Column("BannerUrl", String(255))
    platform = Column("Platform", String(50))
    token_price = Column("TokenPrice", Integer)
    is_featured = Column("IsFeatured", Boolean, nullable=False, default=False, server_default="0")
    is_active = Column("IsActive", Boolean, nullable=False, default=True, server_default="1")
    old_prod_name = Column("OldProdName", String(100))
    old_prod_price = Column("OldProdPrice", DECIMAL(10, 2))
    old_prod_qty = Column("OldProdQty", Integer)
    old_description = Column("OldDescription", String(255))
    old_banner_url = Column("OldBannerUrl", String(255))
    old_platform = Column("OldPlatform", String(50))
    old_token_price = Column("OldTokenPrice", Integer)
    old_is_featured = Column("OldIsFeatured", Boolean)
    old_is_active = Column("OldIsActive", Boolean)
    action_type = Column("ActionType", String(10), nullable=False)
    action_time = Column("ActionTime", DateTime, nullable=False, server_default=func.now())
