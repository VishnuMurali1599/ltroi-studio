# from .env import DATABASE_URL
from app.core.config import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker




engine = create_engine(
    # Access database URL through settings
    # Consider whether any connection arguments are needed

    # 1. Database URL
    settings.database_url,
    # 2. pool_pre_ping
    pool_pre_ping=True,
)


SessionLocal = sessionmaker(
    # Connect the session factory to engine
    # Consider whether to disable autocommit and autoflush

    # 3. bind
    bind=engine,
    # 4. autocommit
    autocommit=False,
    # 5. autoflush
    autoflush=False,
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
    