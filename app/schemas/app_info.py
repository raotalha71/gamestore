from pydantic import BaseModel


class AppInfoRead(BaseModel):
    product_name: str
    version: str
    company: str
    copyright: str
    description: str | None = None

    class Config:
        from_attributes = True
