from typing import Annotated

from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    role: Annotated[str, Field(min_length=4, max_length=5, strip_whitespace=True)]
    username: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]
    password: Annotated[str, Field(min_length=1, max_length=50, strip_whitespace=True)]


class LoginResponse(BaseModel):
    username: str
    role: str
    full_name: str | None = None
    user_id: int | None = None
