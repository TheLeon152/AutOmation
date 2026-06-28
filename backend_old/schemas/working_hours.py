from datetime import time
from enum import IntEnum
from pydantic import BaseModel, model_validator

class Weekday(IntEnum):
    MON = 0
    TUE = 1
    WED = 2
    THU = 3
    FRI = 4

class WorkingHoursDay(BaseModel):
    start_time: time
    end_time: time
    
    @model_validator(mode="after")
    def check_time(self):
        if self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time")
        return self

class WorkingHoursUpdate(BaseModel):
    weekday: Weekday
    start_time: time
    end_time: time

    @model_validator(mode="after")
    def check_time(self):
        if self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time")
        return self

class WorkingHoursBulkUpdate(BaseModel):
    entries: list[WorkingHoursUpdate]

class WorkingHoursRead(BaseModel):
    id: int
    weekday: Weekday
    start_time: time
    end_time: time

    model_config = {
        "from_attributes": True
    }

    @model_validator(mode="after")
    def check_time(self):
        if self.end_time <= self.start_time:
            raise ValueError("end_time must be after start_time")
        return self