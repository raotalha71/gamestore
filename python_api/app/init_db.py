from pathlib import Path

from sqlalchemy import text
from sqlalchemy.engine import make_url

from app.core.config import get_settings
from app.core.database import engine
from app.models import base, admin, app_info, bill, category, product, user
from seed_db import seed_data

EXTRA_TABLES = [
    "tblAdminBackup",
    "tblUserBackup",
    "tblCategoryBackup",
    "tblProductBackup",
    "tblBillBackup",
    "tblAppInfoBackup",
]


def _resolve_sqlite_path(database: str | None) -> Path | None:
    if not database:
        return None
    db_path = Path(database)
    if not db_path.is_absolute():
        base_dir = Path(__file__).resolve().parents[2]
        db_path = (base_dir / db_path).resolve()
    return db_path


def init_db():
    base.Base.metadata.create_all(bind=engine)


def reset_database() -> None:
    settings = get_settings()
    url = make_url(settings.database_url)

    engine.dispose()

    if url.drivername.startswith("sqlite"):
        db_path = _resolve_sqlite_path(url.database)
        if db_path and db_path.exists():
            db_path.unlink()
    else:
        base.Base.metadata.drop_all(bind=engine)
        with engine.begin() as connection:
            for table in EXTRA_TABLES:
                connection.execute(text(f"DROP TABLE IF EXISTS {table};"))

    base.Base.metadata.create_all(bind=engine)

    from app.database_triggers import apply_triggers

    apply_triggers()
    seed_data()


if __name__ == "__main__":
    reset_database()
    print("Database reset and seeded.")
