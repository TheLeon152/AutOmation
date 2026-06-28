from datetime import datetime
from pydantic import BaseModel, model_validator

class FocusBlockBase(BaseModel):
    task_id: int
    start_time: datetime
    end_time: datetime

    @model_validator(mode="after")
    def check_time_order(self):
        if self.end_time < self.start_time:
            raise ValueError("end_time must be after start_time")
        return self

class FocusBlockCreate(FocusBlockBase):
    pass

class FocusBlockUpdate(BaseModel):
    task_id: int | None = None
    start_time: datetime | None = None
    end_time: datetime | None = None

class FocusBlockRead(FocusBlockBase):
    id: int

    model_config = {
        "from_attributes": True
    }

class FocusBlockReadExpanded(BaseModel):
    id: int
    task_id: int

    start_time: datetime
    end_time: datetime

    model_config = {
        "from_attributes": True
    }

    @model_validator(mode="after")
    def check_time_order(self):
        if self.end_time < self.start_time:
            raise ValueError("end_time must be after start_time")
        return self