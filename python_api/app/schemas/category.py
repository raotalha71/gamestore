from datetime import datetime
from typing import Annotated, Optional

from pydantic import BaseModel, Field


class CategoryBase(BaseModel):
    category_name: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]
    category_desc: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    category_name: Optional[Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]] = None
    category_desc: Optional[Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]] = None


class CategoryRead(CategoryBase):
    cat_id: int

    class Config:
        from_attributes = True


class CategoryLogRead(BaseModel):
    log_id: int
    cat_id: int
    category_name: str
    category_desc: str
    old_category_name: Optional[str]
    old_category_desc: Optional[str]
    action_type: str
    action_time: datetime

    class Config:
        from_attributes = True
