from sqlalchemy.orm import Session

from app.models import User, UserLog
from app.schemas import UserCreate, UserUpdate


def list_users(session: Session) -> list[User]:
    return session.query(User).order_by(User.user_name).all()


def get_user_by_id(session: Session, user_id: int) -> User | None:
    return session.get(User, user_id)


def get_user_by_name(session: Session, user_name: str) -> User | None:
    return session.query(User).filter(User.user_name == user_name).first()


def create_user(session: Session, user_in: UserCreate) -> User:
    user = User(
        user_name=user_in.user_name,
        user_age=user_in.user_age,
        user_phone=user_in.user_phone,
        user_pass=user_in.user_pass,
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return user


def update_user(session: Session, user: User, user_in: UserUpdate) -> User:
    if user_in.user_name is not None:
        user.user_name = user_in.user_name
    if user_in.user_age is not None:
        user.user_age = user_in.user_age
    if user_in.user_phone is not None:
        user.user_phone = user_in.user_phone
    if user_in.user_pass is not None:
        user.user_pass = user_in.user_pass
    session.commit()
    session.refresh(user)
    return user


def delete_user(session: Session, user: User) -> None:
    session.delete(user)
    session.commit()


def list_user_logs(session: Session) -> list[UserLog]:
    return session.query(UserLog).order_by(UserLog.log_id.desc()).all()
