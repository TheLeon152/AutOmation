from datetime import datetime
from pydantic import BaseModel

class FocusBlockCreate(BaseModel):
    task_id: int

    start_time: datetime
    end_time: datetime

class FocusBlockRead(BaseModel):
    id: int
    task_id: int

    start_time: datetime
    end_time: datetime

    model_config = {
        "from_attributes": True
    }

class FocusBlockReadDetailed(BaseModel):
    id: int
    task_id: int

    start_time: datetime
    end_time: datetime

    model_config = {
        "from_attributes": True
    }