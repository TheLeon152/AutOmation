from datetime import datetime
from typing import Optional

from pydantic import BaseModel

class MeetingCreate(BaseModel):
    title: str
    start_time: datetime
    end_time: datetime
    category_id: int
    ignore_for_planing: bool = False

""" class MeetingUpdate(BaseModel):
    title: Optional[str]
    start_time: Optional[datetime]
    end_time: Optional[datetime]
    category_id: Optional[int]
    ignore_for_planning: Optional[bool] """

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
    ignore_for_planing: bool

    model_config = {
        "from_attributes": True
    }

class CategoryRead(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }

class MeetingReadDetailed(BaseModel):
    id: int
    title: str
    start_time: datetime
    end_time: datetime
    category: CategoryRead
    ignore_for_planing: bool

    model_config = {
        "from_attributes": True
    }