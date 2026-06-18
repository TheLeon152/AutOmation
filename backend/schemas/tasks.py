from datetime import datetime
from pydantic import BaseModel

from schemas.meeting import CategoryRead

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    deadline: datetime | None = None
    estimated_progress: float | None = 0.0
    cognitave_load: float | None = 0.0
    estimated_time: float | None = 0.0
    category_id: int

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    deadline: datetime | None = None
    estimated_progress: float | None = None
    cognitave_load: float | None = None
    estimated_time: float | None = None
    category_id: int | None = None

class TaskRead(BaseModel):
    id: int
    title: str
    description: str | None = None
    deadline: datetime | None = None
    estimated_progress: float
    cognitave_load: float
    estimated_time: float
    category_id: int

    model_config = {
        "from_attributes": True
    }

class TaskReadDetailed(BaseModel):
    id: int
    title: str
    description: str | None = None
    deadline: datetime | None = None
    estimated_progress: float
    cognitave_load: float
    estimated_time: float
    category: CategoryRead

    model_config = {
        "from_attributes": True
    }