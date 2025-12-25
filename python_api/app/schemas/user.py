from datetime import datetime
from typing import Annotated, Optional

from pydantic import BaseModel, Field


class UserBase(BaseModel):
    user_name: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]
    user_age: Annotated[int, Field(ge=0)]
    user_phone: Annotated[str, Field(min_length=1, max_length=15, strip_whitespace=True)]


class UserCreate(UserBase):
    user_pass: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]


class UserUpdate(BaseModel):
    user_name: Optional[Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]] = None
    user_age: Optional[Annotated[int, Field(ge=0)]] = None
    user_phone: Optional[Annotated[str, Field(min_length=1, max_length=15, strip_whitespace=True)]] = None
    user_pass: Optional[Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]] = None


class UserRead(UserBase):
    user_id: int

    class Config:
        from_attributes = True


class UserLogRead(BaseModel):
    log_id: int
    user_name: str
    user_age: int
    user_phone: str
    user_pass: str
    action_type: str
    action_time: datetime
    old_user_name: Optional[str]
    old_user_age: Optional[int]
    old_user_phone: Optional[str]
    old_user_pass: Optional[str]

    class Config:
        from_attributes = True
