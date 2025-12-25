from datetime import datetime
from typing import Annotated, Optional

from pydantic import BaseModel, Field


class ProductBase(BaseModel):
    prod_name: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]
    prod_cat_id: Annotated[int, Field(ge=1)]
    prod_price: Annotated[float, Field(ge=0)]
    prod_qty: Annotated[int, Field(ge=0)]
    description: Optional[Annotated[str, Field(max_length=255, strip_whitespace=True)]] = None
    banner_url: Optional[Annotated[str, Field(max_length=255, strip_whitespace=True)]] = None
    platform: Optional[Annotated[str, Field(max_length=50, strip_whitespace=True)]] = None
    token_price: Optional[Annotated[int, Field(ge=0)]] = None
    is_featured: bool = False
    is_active: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    prod_name: Optional[Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]] = None
    prod_cat_id: Optional[Annotated[int, Field(ge=1)]] = None
    prod_price: Optional[Annotated[float, Field(ge=0)]] = None
    prod_qty: Optional[Annotated[int, Field(ge=0)]] = None
    description: Optional[Annotated[str, Field(max_length=255, strip_whitespace=True)]] = None
    banner_url: Optional[Annotated[str, Field(max_length=255, strip_whitespace=True)]] = None
    platform: Optional[Annotated[str, Field(max_length=50, strip_whitespace=True)]] = None
    token_price: Optional[Annotated[int, Field(ge=0)]] = None
    is_featured: Optional[bool] = None
    is_active: Optional[bool] = None


class ProductRead(ProductBase):
    prod_id: int
    category_name: Optional[str]

    class Config:
        from_attributes = True


class ProductLogRead(BaseModel):
    log_id: int
    prod_name: str
    prod_cat_id: int
    prod_price: float
    prod_qty: int
    description: Optional[str]
    banner_url: Optional[str]
    platform: Optional[str]
    token_price: Optional[int]
    is_featured: bool
    is_active: bool
    old_prod_name: Optional[str]
    old_prod_price: Optional[float]
    old_prod_qty: Optional[int]
    old_description: Optional[str]
    old_banner_url: Optional[str]
    old_platform: Optional[str]
    old_token_price: Optional[int]
    old_is_featured: Optional[bool]
    old_is_active: Optional[bool]
    action_type: str
    action_time: datetime

    class Config:
        from_attributes = True
