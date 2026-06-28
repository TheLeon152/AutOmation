from datetime import datetime
from pydantic import BaseModel, Field

from models.tasks import TaskPriority, TaskStatus
from schemas.category import CategoryRead

class TaskCreate(BaseModel):
    title: str
    description: str | None = None
    deadline: datetime | None = None
    estimated_progress: float = 0
    cognitive_load: float = Field(ge=0.0, le=1.0)
    estimated_time_minutes: int | None = 0
    category_id: int
    priority: TaskPriority = TaskPriority.MEDIUM
    status: TaskStatus = TaskStatus.OPEN

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    deadline: datetime | None = None
    estimated_progress: float | None = None
    cognitive_load: float | None = None
    estimated_time_minutes: int | None = None
    category_id: int | None = None
    priority: TaskPriority | None = None
    status: TaskStatus | None = None

class TaskRead(BaseModel):
    id: int
    title: str
    description: str | None = None
    deadline: datetime | None = None
    estimated_progress: float = Field(ge=0.0, le=1.0)
    cognitive_load: float= Field(ge=0.0, le=1.0)
    estimated_time_minutes: int
    category_id: int
    priority: TaskPriority
    status: TaskStatus

    model_config = {
        "from_attributes": True
    }

class TaskReadWithCategory(BaseModel):
    id: int
    title: str
    description: str | None = None
    deadline: datetime | None = None
    estimated_progress: float = Field(ge=0.0, le=1.0)
    cognitive_load: float= Field(ge=0.0, le=1.0)
    estimated_time_minutes: int
    category: CategoryRead
    priority: TaskPriority
    status: TaskStatus

    model_config = {
        "from_attributes": True
    }