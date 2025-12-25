from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps.database import get_db
from app.crud import admin as admin_crud
from app.crud import user as user_crud
from app.schemas import LoginRequest, LoginResponse

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    role = request.role.lower()
    if role == "admin":
        admin_obj = admin_crud.get_admin(db, request.username)
        if not admin_obj or admin_obj.password != request.password:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid admin credentials",
            )
        return LoginResponse(
            username=admin_obj.admin_id,
            role="Admin",
            full_name=admin_obj.full_name,
            user_id=None,
        )
    if role == "user":
        user_obj = user_crud.get_user_by_name(db, request.username)
        if not user_obj or user_obj.user_pass != request.password:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid user credentials",
            )
        return LoginResponse(
            username=user_obj.user_name,
            role="User",
            full_name=user_obj.user_name,
            user_id=user_obj.user_id,
        )
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail="Role must be Admin or User",
    )
