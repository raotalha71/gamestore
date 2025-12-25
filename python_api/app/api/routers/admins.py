from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps.database import get_db
from app.crud import admin as admin_crud
from app.schemas import AdminCreate, AdminLogRead, AdminRead, AdminUpdate

router = APIRouter(prefix="/admins", tags=["admins"])


@router.get("", response_model=list[AdminRead])
def read_admins(db: Session = Depends(get_db)):
    return admin_crud.list_admins(db)


@router.post("", response_model=AdminRead, status_code=status.HTTP_201_CREATED)
def create_admin(admin_in: AdminCreate, db: Session = Depends(get_db)):
    existing = admin_crud.get_admin(db, admin_in.admin_id)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Admin ID already exists",
        )
    return admin_crud.create_admin(db, admin_in)


@router.get("/logs", response_model=list[AdminLogRead])
def read_admin_logs(db: Session = Depends(get_db)):
    return admin_crud.list_admin_logs(db)


@router.get("/{admin_id}", response_model=AdminRead)
def read_admin(admin_id: str, db: Session = Depends(get_db)):
    admin_obj = admin_crud.get_admin(db, admin_id)
    if not admin_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found")
    return admin_obj


@router.put("/{admin_id}", response_model=AdminRead)
def update_admin(admin_id: str, admin_in: AdminUpdate, db: Session = Depends(get_db)):
    admin_obj = admin_crud.get_admin(db, admin_id)
    if not admin_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found")
    return admin_crud.update_admin(db, admin_obj, admin_in)


@router.delete("/{admin_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_admin(admin_id: str, db: Session = Depends(get_db)):
    admin_obj = admin_crud.get_admin(db, admin_id)
    if not admin_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found")
    admin_crud.delete_admin(db, admin_obj)
