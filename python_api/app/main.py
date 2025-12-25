from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers import (
    admins,
    app_info,
    auth,
    bills,
    categories,
    orders,
    products,
    users,
)
from app.core.config import get_settings
from app.init_db import reset_database

settings = get_settings()

app = FastAPI(title=settings.app_name)

reset_database()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_origin],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(admins.router)
app.include_router(users.router)
app.include_router(categories.router)
app.include_router(orders.router)
app.include_router(products.router)
app.include_router(bills.router)
app.include_router(app_info.router)


@app.get("/")
def health_check():
    return {"app": settings.app_name, "status": "ok"}
