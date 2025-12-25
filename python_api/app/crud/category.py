from sqlalchemy.orm import Session

from app.models import Category, CategoryLog, Product
from app.schemas import CategoryCreate, CategoryUpdate


def list_categories(session: Session) -> list[Category]:
    return session.query(Category).order_by(Category.category_name).all()


def get_category(session: Session, cat_id: int) -> Category | None:
    return session.get(Category, cat_id)


def get_category_by_name(session: Session, category_name: str) -> Category | None:
    return (
        session.query(Category)
        .filter(Category.category_name == category_name)
        .first()
    )


def create_category(session: Session, category_in: CategoryCreate) -> Category:
    category = Category(
        category_name=category_in.category_name,
        category_desc=category_in.category_desc,
    )
    session.add(category)
    session.commit()
    session.refresh(category)
    return category


def update_category(
    session: Session, category: Category, category_in: CategoryUpdate
) -> Category:
    if category_in.category_name is not None:
        category.category_name = category_in.category_name
    if category_in.category_desc is not None:
        category.category_desc = category_in.category_desc
    session.commit()
    session.refresh(category)
    return category


def delete_category(session: Session, category: Category) -> None:
    session.delete(category)
    session.commit()


def list_category_logs(session: Session) -> list[CategoryLog]:
    return session.query(CategoryLog).order_by(CategoryLog.log_id.desc()).all()


def category_has_products(session: Session, cat_id: int) -> bool:
    return (
        session.query(Product.prod_id)
        .filter(Product.prod_cat_id == cat_id)
        .first()
        is not None
    )
