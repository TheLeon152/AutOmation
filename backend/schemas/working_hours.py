from datetime import time
from pydantic import BaseModel
from typing import Dict

class WorkingHoursDay(BaseModel):
    start_time: time
    end_time: time

class WorkingHoursWeekUpdate(BaseModel):
    week: Dict[int, WorkingHoursDay]

class WorkingHoursRead(BaseModel):
    id: int
    weekday: int
    start_time: time
    end_time: time

    model_config = {
        "from_attributes": True
    }