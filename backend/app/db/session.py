# from .env import DATABASE_URL
from app.core.config import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

engine = create_engine(
    # Access database URL through settings
    # Consider whether any connection arguments are needed
)

SessionLocal = sessionmaker(
    # Connect the session factory to engine
    # Consider whether to disable autocommit and autoflush
)