from datetime import date, datetime

from pydantic import BaseModel, Field

from app.enums import GoalStatus


class GoalBase(BaseModel):
    name: str
    description: str | None = None
    weekly_target_minutes: int = Field(gt=0)
    start_date: date
    end_date: date


class GoalCreate(GoalBase):
    pass


class GoalUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    weekly_target_minutes: int | None = Field(default=None, gt=0)
    start_date: date | None = None
    end_date: date | None = None


class GoalResponse(GoalBase):
    id: int
    status: GoalStatus
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }
