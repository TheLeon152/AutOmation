from datetime import datetime
from typing import Optional

from pydantic import BaseModel, model_validator

from schemas.category import CategoryRead

class MeetingCreate(BaseModel):
    title: str
    start_time: datetime
    end_time: datetime
    category_id: int
    ignore_for_planning: bool = False

class MeetingUpdate(BaseModel):
    title: str | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None
    category_id: int | None = None
    ignore_for_planning: bool | None = None

class MeetingRead(BaseModel):
    id: int
    title: str
    start_time: datetime
    end_time: datetime
    category_id: int
    ignore_for_planning: bool

    model_config = {
        "from_attributes": True
    }

    @model_validator(mode="after")
    def check_time_order(self):
        if self.end_time < self.start_time:
            raise ValueError("end_time must be after start_time")
        return self

class MeetingReadExtended(BaseModel):
    id: int
    title: str
    start_time: datetime
    end_time: datetime
    category: CategoryRead
    ignore_for_planning: bool

    model_config = {
        "from_attributes": True
    }

    @model_validator(mode="after")
    def check_time_order(self):
        if self.end_time < self.start_time:
            raise ValueError("end_time must be after start_time")
        return self