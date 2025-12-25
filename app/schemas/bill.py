from datetime import datetime
from decimal import Decimal
from typing import Annotated, Optional

from pydantic import BaseModel, Field


class BillBase(BaseModel):
    user_id: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]
    sell_date: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]
    total_amt: Decimal


class BillCreate(BillBase):
    pass


class BillRead(BillBase):
    bill_id: int

    class Config:
        from_attributes = True


class BillLogRead(BaseModel):
    log_id: int
    bill_id: int
    user_id: str
    sell_date: str
    total_amt: Decimal
    action_type: str
    action_time: datetime

    class Config:
        from_attributes = True
