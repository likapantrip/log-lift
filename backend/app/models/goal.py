from datetime import date, datetime
from typing import TYPE_CHECKING

from sqlalchemy import (
    BigInteger,
    CheckConstraint,
    Date,
    DateTime,
    Identity,
    Integer,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db import Base
from app.enums import GoalStatus

if TYPE_CHECKING:
    from app.models.learning_log import LearningLog

class Goal(Base):
    __tablename__ = "goals"

    __table_args__ = (
        CheckConstraint(
            "end_date >= start_date",
            name="chk_goals_date",
        ),
        CheckConstraint(
            "weekly_target_minutes > 0",
            name="chk_weekly_target_positive",
        ),
        CheckConstraint(
            "status IN (0, 1, 2)",
            name="chk_goals_status",
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True,
    )

    name: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    description: Mapped[str | None] = mapped_column(
        Text,
        nullable=True,
    )

    weekly_target_minutes: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )

    start_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    end_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )

    status: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        default=GoalStatus.ACTIVE,
        server_default="0",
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

    learning_logs: Mapped[list["LearningLog"]] = relationship(
        back_populates="goal",
    )
