from datetime import datetime
from typing import Annotated, Optional

from pydantic import BaseModel, Field


class AdminBase(BaseModel):
    full_name: Annotated[str, Field(min_length=1, max_length=100, strip_whitespace=True)]


class AdminCreate(AdminBase):
    admin_id: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]
    password: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]


class AdminUpdate(BaseModel):
    full_name: Optional[Annotated[str, Field(min_length=1, max_length=100, strip_whitespace=True)]] = None
    password: Optional[Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]] = None


class AdminRead(AdminBase):
    admin_id: str

    class Config:
        from_attributes = True


class AdminLogRead(BaseModel):
    log_id: int
    admin_id: str
    action_type: str
    action_time: datetime
    password: str
    full_name: str
    old_password: Optional[str]
    old_full_name: Optional[str]

    class Config:
        from_attributes = True
