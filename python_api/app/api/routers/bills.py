from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps.database import get_db
from app.crud import bill as bill_crud
from app.schemas import BillCreate, BillLogRead, BillRead

router = APIRouter(prefix="/bills", tags=["bills"])


@router.get("", response_model=list[BillRead])
def read_bills(db: Session = Depends(get_db)):
    return bill_crud.list_bills(db)


@router.post("", response_model=BillRead, status_code=status.HTTP_201_CREATED)
def create_bill(bill_in: BillCreate, db: Session = Depends(get_db)):
    return bill_crud.create_bill(db, bill_in)


@router.get("/logs", response_model=list[BillLogRead])
def read_bill_logs(db: Session = Depends(get_db)):
    return bill_crud.list_bill_logs(db)
