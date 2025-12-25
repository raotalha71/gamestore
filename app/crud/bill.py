from sqlalchemy.orm import Session

from app.models import Bill, BillLog
from app.schemas import BillCreate


def list_bills(session: Session) -> list[Bill]:
    return session.query(Bill).order_by(Bill.bill_id.desc()).all()


def create_bill(session: Session, bill_in: BillCreate) -> Bill:
    bill = Bill(
        user_id=bill_in.user_id,
        sell_date=bill_in.sell_date,
        total_amt=bill_in.total_amt,
    )
    session.add(bill)
    session.commit()
    session.refresh(bill)
    return bill


def list_bill_logs(session: Session) -> list[BillLog]:
    return session.query(BillLog).order_by(BillLog.log_id.desc()).all()
