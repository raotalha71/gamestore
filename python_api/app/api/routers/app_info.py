from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps.database import get_db
from app.crud import app_info as app_info_crud
from app.schemas import AppInfoRead

router = APIRouter(prefix="/app-info", tags=["app-info"])


@router.get("", response_model=AppInfoRead)
def read_app_info(db: Session = Depends(get_db)):
    info = app_info_crud.get_app_info(db)
    if not info:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Application info not configured",
        )
    return info
