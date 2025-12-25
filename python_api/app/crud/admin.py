from sqlalchemy.orm import Session

from app.models import Admin, AdminLog
from app.schemas import AdminCreate, AdminUpdate


def list_admins(session: Session) -> list[Admin]:
    return session.query(Admin).order_by(Admin.admin_id).all()


def get_admin(session: Session, admin_id: str) -> Admin | None:
    return session.get(Admin, admin_id)


def create_admin(session: Session, admin_in: AdminCreate) -> Admin:
    admin = Admin(
        admin_id=admin_in.admin_id,
        password=admin_in.password,
        full_name=admin_in.full_name,
    )
    session.add(admin)
    session.commit()
    session.refresh(admin)
    return admin


def update_admin(session: Session, admin: Admin, admin_in: AdminUpdate) -> Admin:
    if admin_in.password is not None:
        admin.password = admin_in.password
    if admin_in.full_name is not None:
        admin.full_name = admin_in.full_name
    session.commit()
    session.refresh(admin)
    return admin


def delete_admin(session: Session, admin: Admin) -> None:
    session.delete(admin)
    session.commit()


def list_admin_logs(session: Session) -> list[AdminLog]:
    return session.query(AdminLog).order_by(AdminLog.log_id.desc()).all()
