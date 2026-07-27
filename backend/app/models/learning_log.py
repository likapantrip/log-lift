from datetime import date, datetime
from typing import TYPE_CHECKING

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
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base

if TYPE_CHECKING:
    from app.models.goal import Goal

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

    goal: Mapped["Goal"] = relationship(
        back_populates="learning_logs",
    )
