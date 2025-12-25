from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import Category, Product, ProductLog
from app.schemas import ProductCreate, ProductUpdate


def list_products(
    session: Session,
    category_id: int | None = None,
    *,
    is_active: bool | None = None,
    is_featured: bool | None = None,
    limit: int | None = None,
) -> list[Product]:
    stmt = select(Product).options(joinedload(Product.category))
    if category_id is not None:
        stmt = stmt.where(Product.prod_cat_id == category_id)
    if is_active is not None:
        stmt = stmt.where(Product.is_active == is_active)
    if is_featured is not None:
        stmt = stmt.where(Product.is_featured == is_featured)
    stmt = stmt.order_by(Product.prod_name)
    if limit is not None:
        stmt = stmt.limit(limit)
    return session.execute(stmt).scalars().all()


def get_product(session: Session, prod_id: int) -> Product | None:
    return session.get(Product, prod_id)


def find_duplicate(
    session: Session, prod_name: str, prod_cat_id: int
) -> Product | None:
    return (
        session.query(Product)
        .filter(
            Product.prod_name == prod_name,
            Product.prod_cat_id == prod_cat_id,
        )
        .first()
    )


def create_product(session: Session, product_in: ProductCreate) -> Product:
    product = Product(
        prod_name=product_in.prod_name,
        prod_cat_id=product_in.prod_cat_id,
        prod_price=product_in.prod_price,
        prod_qty=product_in.prod_qty,
        description=product_in.description,
        banner_url=product_in.banner_url,
        platform=product_in.platform,
        token_price=product_in.token_price,
        is_featured=product_in.is_featured,
        is_active=product_in.is_active,
    )
    session.add(product)
    session.commit()
    session.refresh(product)
    return product


def update_product(
    session: Session, product: Product, product_in: ProductUpdate
) -> Product:
    if product_in.prod_name is not None:
        product.prod_name = product_in.prod_name
    if product_in.prod_cat_id is not None:
        product.prod_cat_id = product_in.prod_cat_id
    if product_in.prod_price is not None:
        product.prod_price = product_in.prod_price
    if product_in.prod_qty is not None:
        product.prod_qty = product_in.prod_qty
    if product_in.description is not None:
        product.description = product_in.description
    if product_in.banner_url is not None:
        product.banner_url = product_in.banner_url
    if product_in.platform is not None:
        product.platform = product_in.platform
    if product_in.token_price is not None:
        product.token_price = product_in.token_price
    if product_in.is_featured is not None:
        product.is_featured = product_in.is_featured
    if product_in.is_active is not None:
        product.is_active = product_in.is_active
    session.commit()
    session.refresh(product)
    return product


def delete_product(session: Session, product: Product) -> None:
    session.delete(product)
    session.commit()


def list_product_logs(session: Session) -> list[ProductLog]:
    return session.query(ProductLog).order_by(ProductLog.log_id.desc()).all()
