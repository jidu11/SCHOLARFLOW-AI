import uuid

from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    String,
    func,
)

from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class University(Base):
    """
    Represents a university institution
    registered in SCHOLARFLOW AI.
    """

    __tablename__ = "universities"

    # Primary key
    id: Mapped[uuid.UUID] = mapped_column(
        primary_key=True,
        default=uuid.uuid4,
    )

    # University name
    name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )

    # Unique institution identifier
    slug: Mapped[str] = mapped_column(
        String(100),
        unique=True,
        index=True,
        nullable=False,
    )

    # Country where the university operates
    country: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    # Official university contact email
    contact_email: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    # Institution account status
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        default=True,
        nullable=False,
    )

    # Record creation timestamp
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # Record update timestamp
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )