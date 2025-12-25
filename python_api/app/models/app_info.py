from sqlalchemy import Column, String

from app.models.base import Base


class AppInfo(Base):
    __tablename__ = "tblAppInfo"

    product_name = Column("ProductName", String(100), primary_key=True)
    version = Column("Version", String(50), nullable=False)
    company = Column("Company", String(100), nullable=False)
    copyright = Column("Copyright", String(100), nullable=False)
    description = Column("Description", String)
