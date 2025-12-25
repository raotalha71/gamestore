from decimal import Decimal

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from app.models import Order, OrderItem, Product, User
from app.schemas import OrderCreate, OrderUpdateStatus


class OrderValidationError(ValueError):
    """Raised when an order cannot be created due to business rules."""


def list_orders(session: Session, user_id: int | None = None, status: str | None = None) -> list[Order]:
    stmt = (
        select(Order)
        .options(
            joinedload(Order.user),
            joinedload(Order.items).joinedload(OrderItem.product),
        )
        .order_by(Order.created_at.desc())
    )
    if user_id is not None:
        stmt = stmt.where(Order.user_id == user_id)
    if status is not None:
        stmt = stmt.where(Order.status == status)
    return session.execute(stmt).scalars().unique().all()


def get_order(session: Session, order_id: int) -> Order | None:
    stmt = (
        select(Order)
        .options(
            joinedload(Order.user),
            joinedload(Order.items).joinedload(OrderItem.product),
        )
        .where(Order.order_id == order_id)
    )
    return session.execute(stmt).scalars().unique().one_or_none()


def create_order(session: Session, order_in: OrderCreate) -> Order:
    user = session.get(User, order_in.user_id)
    if user is None:
        raise OrderValidationError("User not found")

    if not order_in.items:
        raise OrderValidationError("Order must contain at least one item")

    products: list[tuple[Product, int]] = []
    total_amount = Decimal("0.00")

    for item in order_in.items:
        product = session.get(Product, item.product_id)
        if product is None or not product.is_active:
            raise OrderValidationError("One or more products are unavailable")
        if product.prod_qty < item.quantity:
            raise OrderValidationError(f"Not enough stock for {product.prod_name}")

        products.append((product, item.quantity))
        line_total = Decimal(product.prod_price) * item.quantity
        total_amount += line_total

    order = Order(
        user_id=order_in.user_id,
        payment_method=order_in.payment_method,
        total_amount=total_amount,
        status="Pending",
        payment_status="Pending",
    )
    session.add(order)
    session.flush()

    for product, quantity in products:
        product.prod_qty -= quantity
        session.add(
            OrderItem(
                order_id=order.order_id,
                product_id=product.prod_id,
                quantity=quantity,
                unit_price=product.prod_price,
                token_price=product.token_price,
            )
        )

    session.commit()
    session.refresh(order)
    return order


def update_order_status(session: Session, order: Order, payload: OrderUpdateStatus) -> Order:
    order.status = payload.status
    order.payment_status = payload.payment_status
    session.commit()
    session.refresh(order)
    return order
