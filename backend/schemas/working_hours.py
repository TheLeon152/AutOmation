from datetime import time
from pydantic import BaseModel

class WorkingHoursCreate(BaseModel):
    weekday: int
    start_time: time
    end_time: time

class WorkingHoursUpdate(BaseModel):
    weekday: int
    start_time: time
    end_time: time

class WorkingHoursRead(BaseModel):
    id: int
    
    weekday: int
    start_time: time
    end_time: time

    model_config = {
        "from_attributes": True
    }