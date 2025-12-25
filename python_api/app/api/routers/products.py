from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps.database import get_db
from app.crud import category as category_crud
from app.crud import product as product_crud
from app.models import Product, ProductLog
from app.schemas import ProductCreate, ProductLogRead, ProductRead, ProductUpdate

router = APIRouter(prefix="/products", tags=["products"])


def serialize_product(product: Product) -> ProductRead:
    return ProductRead(
        prod_id=product.prod_id,
        prod_name=product.prod_name,
        prod_cat_id=product.prod_cat_id,
        prod_price=float(product.prod_price),
        prod_qty=product.prod_qty,
        description=product.description,
        banner_url=product.banner_url,
        platform=product.platform,
        token_price=product.token_price,
        is_featured=product.is_featured,
        is_active=product.is_active,
        category_name=product.category.category_name if product.category else None,
    )


def serialize_product_log(log: ProductLog) -> ProductLogRead:
    return ProductLogRead(
        log_id=log.log_id,
        prod_name=log.prod_name,
        prod_cat_id=log.prod_cat_id,
        prod_price=float(log.prod_price),
        prod_qty=log.prod_qty,
        description=log.description,
        banner_url=log.banner_url,
        platform=log.platform,
        token_price=log.token_price,
        is_featured=log.is_featured,
        is_active=log.is_active,
        old_prod_name=log.old_prod_name,
        old_prod_price=float(log.old_prod_price) if log.old_prod_price is not None else None,
        old_prod_qty=log.old_prod_qty,
        old_description=log.old_description,
        old_banner_url=log.old_banner_url,
        old_platform=log.old_platform,
        old_token_price=log.old_token_price,
        old_is_featured=log.old_is_featured,
        old_is_active=log.old_is_active,
        action_type=log.action_type,
        action_time=log.action_time,
    )


@router.get("", response_model=list[ProductRead])
def read_products(
    category_id: int | None = Query(default=None, ge=1),
    is_active: bool | None = Query(default=None),
    is_featured: bool | None = Query(default=None),
    limit: int | None = Query(default=None, ge=1, le=200),
    db: Session = Depends(get_db),
):
    products = product_crud.list_products(
        db,
        category_id=category_id,
        is_active=is_active,
        is_featured=is_featured,
        limit=limit,
    )
    return [serialize_product(item) for item in products]


@router.post("", response_model=ProductRead, status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate, db: Session = Depends(get_db)):
    category = category_crud.get_category(db, product_in.prod_cat_id)
    if not category:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    duplicate = product_crud.find_duplicate(db, product_in.prod_name, product_in.prod_cat_id)
    if duplicate:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Product already exists in category",
        )
    product = product_crud.create_product(db, product_in)
    return serialize_product(product)


@router.get("/logs", response_model=list[ProductLogRead])
def read_product_logs(db: Session = Depends(get_db)):
    logs = product_crud.list_product_logs(db)
    return [serialize_product_log(item) for item in logs]


@router.get("/{prod_id}", response_model=ProductRead)
def read_product(prod_id: int, db: Session = Depends(get_db)):
    product = product_crud.get_product(db, prod_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return serialize_product(product)


@router.put("/{prod_id}", response_model=ProductRead)
def update_product(prod_id: int, product_in: ProductUpdate, db: Session = Depends(get_db)):
    product = product_crud.get_product(db, prod_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    if product_in.prod_cat_id is not None:
        category = category_crud.get_category(db, product_in.prod_cat_id)
        if not category:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Category not found")
    if product_in.prod_name is not None or product_in.prod_cat_id is not None:
        name = product_in.prod_name or product.prod_name
        cat_id = product_in.prod_cat_id or product.prod_cat_id
        duplicate = product_crud.find_duplicate(db, name, cat_id)
        if duplicate and duplicate.prod_id != prod_id:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Product already exists in category",
            )
    product = product_crud.update_product(db, product, product_in)
    return serialize_product(product)


@router.delete("/{prod_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(prod_id: int, db: Session = Depends(get_db)):
    product = product_crud.get_product(db, prod_id)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    product_crud.delete_product(db, product)


