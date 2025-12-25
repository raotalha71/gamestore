from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.api.deps.database import get_db
from app.crud import order as order_crud
from app.crud.order import OrderValidationError
from app.schemas import (
    OrderCreate,
    OrderItemRead,
    OrderListItem,
    OrderRead,
    OrderUpdateStatus,
)

router = APIRouter(prefix="/orders", tags=["orders"])


def _map_order(order) -> OrderRead:
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return OrderRead(
        order_id=order.order_id,
        user_id=order.user_id,
        user_name=order.user.user_name if order.user else "Unknown",
        status=order.status,
        payment_method=order.payment_method,
        payment_status=order.payment_status,
        total_amount=order.total_amount,
        created_at=order.created_at,
        updated_at=order.updated_at,
        items=[
            OrderItemRead(
                order_item_id=item.order_item_id,
                product_id=item.product_id,
                product_name=item.product.prod_name if item.product else "",
                quantity=item.quantity,
                unit_price=item.unit_price,
                token_price=item.token_price,
                banner_url=item.product.banner_url if item.product else None,
            )
            for item in order.items
        ],
    )


@router.post("", response_model=OrderRead, status_code=status.HTTP_201_CREATED)
def create_order(payload: OrderCreate, db: Session = Depends(get_db)):
    try:
        order = order_crud.create_order(db, payload)
    except OrderValidationError as exc:  # pragma: no cover - FastAPI handles HTTP
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc))
    order = order_crud.get_order(db, order.order_id)
    return _map_order(order)


@router.get("", response_model=list[OrderListItem])
def read_orders(
    user_id: int | None = Query(default=None, ge=1),
    status_filter: str | None = Query(default=None, min_length=2, max_length=20),
    db: Session = Depends(get_db),
):
    orders = order_crud.list_orders(db, user_id=user_id, status=status_filter)
    return [
        OrderListItem(
            order_id=order.order_id,
            user_name=order.user.user_name if order.user else "Unknown",
            status=order.status,
            payment_status=order.payment_status,
            total_amount=order.total_amount,
            created_at=order.created_at,
        )
        for order in orders
    ]


@router.get("/{order_id}", response_model=OrderRead)
def read_order(order_id: int, db: Session = Depends(get_db)):
    order = order_crud.get_order(db, order_id)
    return _map_order(order)


@router.put("/{order_id}/status", response_model=OrderRead)
def update_order_status(order_id: int, payload: OrderUpdateStatus, db: Session = Depends(get_db)):
    order = order_crud.get_order(db, order_id)
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    order = order_crud.update_order_status(db, order, payload)
    order = order_crud.get_order(db, order.order_id)
    return _map_order(order)
