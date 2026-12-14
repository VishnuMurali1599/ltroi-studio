from sqlalchemy import String, DateTime
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base import Base
from datetime import datetime
from sqlalchemy import func
from sqlalchemy.orm import relationship

class Conversation(Base):
    __tablename__ = "conversations"

    id: Mapped[int] = mapped_column(primary_key=True)
    title : Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )
    # created_at : Mapped[DateTime]
    # updated_at : Mapped[DateTime]

     # 1. Set once by PostgreSQL when the row is first inserted
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # 2. Set by PostgreSQL on insert, and updated automatically on every SQLAlchemy UPDATE
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
    
    # Realtionship Declaration
    messages: Mapped[list["Message"]] = relationship(
    # back_populates
    back_populates="conversation",
    # cascade behavior
    cascade="all, delete-orphan"
    )


    