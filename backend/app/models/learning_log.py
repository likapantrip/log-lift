from datetime import date, datetime

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Date,
    DateTime,
    ForeignKey,
    Identity,
    Index,
    Integer,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class LearningLog(Base):
    __tablename__ = "learning_logs"

    __table_args__ = (
        CheckConstraint(
            "study_minutes > 0",
            name="chk_study_minutes_positive",
        ),
        Index(
            "idx_learning_logs_goal_id_study_date",
            "goal_id",
            "study_date",
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True,
    )

    goal_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "goals.id",
            ondelete="RESTRICT",
        ),
        nullable=False,
    )

    study_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    study_minutes: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    result: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    reflection: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
