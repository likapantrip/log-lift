from datetime import date, datetime

from pydantic import BaseModel, Field


class LearningLogBase(BaseModel):
    goal_id: int
    study_date: date
    study_minutes: int = Field(gt=0)
    result: str | None = None
    reflection: str | None = None


class LearningLogCreate(LearningLogBase):
    pass


class LearningLogUpdate(BaseModel):
    study_date: date | None = None
    study_minutes: int | None = Field(default=None, gt=0)
    result: str | None = None
    reflection: str | None = None


class LearningLogResponse(LearningLogBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True
    }
