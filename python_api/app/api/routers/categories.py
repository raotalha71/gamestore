from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps.database import get_db
from app.crud import category as category_crud
from app.schemas import CategoryCreate, CategoryLogRead, CategoryRead, CategoryUpdate

router = APIRouter(prefix="/categories", tags=["categories"])


@router.get("", response_model=list[CategoryRead])
def read_categories(db: Session = Depends(get_db)):
    return category_crud.list_categories(db)


@router.post("", response_model=CategoryRead, status_code=status.HTTP_201_CREATED)
def create_category(category_in: CategoryCreate, db: Session = Depends(get_db)):
    existing = category_crud.get_category_by_name(db, category_in.category_name)
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Category name already exists",
        )
    return category_crud.create_category(db, category_in)


@router.get("/logs", response_model=list[CategoryLogRead])
def read_category_logs(db: Session = Depends(get_db)):
    return category_crud.list_category_logs(db)


@router.get("/{cat_id}", response_model=CategoryRead)
def read_category(cat_id: int, db: Session = Depends(get_db)):
    category_obj = category_crud.get_category(db, cat_id)
    if not category_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )
    return category_obj


@router.put("/{cat_id}", response_model=CategoryRead)
def update_category(cat_id: int, category_in: CategoryUpdate, db: Session = Depends(get_db)):
    category_obj = category_crud.get_category(db, cat_id)
    if not category_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )
    if category_in.category_name and category_in.category_name != category_obj.category_name:
        existing = category_crud.get_category_by_name(db, category_in.category_name)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Category name already exists",
            )
    return category_crud.update_category(db, category_obj, category_in)


@router.delete("/{cat_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(cat_id: int, db: Session = Depends(get_db)):
    category_obj = category_crud.get_category(db, cat_id)
    if not category_obj:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found",
        )
    if category_crud.category_has_products(db, category_obj.cat_id):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Remove linked products before deleting this category",
        )
    category_crud.delete_category(db, category_obj)
