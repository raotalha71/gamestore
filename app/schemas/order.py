from datetime import datetime
from decimal import Decimal
from typing import Annotated, List, Optional

from pydantic import BaseModel, Field


class OrderItemCreate(BaseModel):
    product_id: Annotated[int, Field(ge=1)]
    quantity: Annotated[int, Field(ge=1)]


class OrderItemRead(BaseModel):
    order_item_id: int
    product_id: int
    product_name: str
    quantity: int
    unit_price: Decimal
    token_price: Optional[int]
    banner_url: Optional[str]

    class Config:
        from_attributes = True


class OrderCreate(BaseModel):
    user_id: Annotated[int, Field(ge=1)]
    payment_method: Annotated[str, Field(min_length=2, max_length=20, strip_whitespace=True)]
    items: Annotated[List[OrderItemCreate], Field(min_length=1)]


class OrderUpdateStatus(BaseModel):
    status: Annotated[str, Field(min_length=2, max_length=20, strip_whitespace=True)]
    payment_status: Annotated[str, Field(min_length=2, max_length=20, strip_whitespace=True)]


class OrderSummary(BaseModel):
    total_amount: Decimal
    total_items: int


class OrderRead(BaseModel):
    order_id: int
    user_id: int
    user_name: str
    status: str
    payment_method: str
    payment_status: str
    total_amount: Decimal
    created_at: datetime
    updated_at: datetime
    items: list[OrderItemRead]

    class Config:
        from_attributes = True


class OrderListItem(BaseModel):
    order_id: int
    user_name: str
    status: str
    payment_status: str
    total_amount: Decimal
    created_at: datetime

    class Config:
        from_attributes = True
