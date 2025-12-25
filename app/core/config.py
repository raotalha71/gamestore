from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings



class Settings(BaseSettings):
    app_name: str = Field(default="Game Store API")
    database_url: str = Field(default="sqlite:///./game.db")
    echo_sql: bool = Field(default=False)
    frontend_origin: str = Field(default="http://localhost:5173")

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
