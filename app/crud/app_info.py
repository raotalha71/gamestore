from sqlalchemy.orm import Session

from app.models import AppInfo


def get_app_info(session: Session) -> AppInfo | None:
    return session.query(AppInfo).first()
