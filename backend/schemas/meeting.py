from datetime import datetime

from pydantic import BaseModel

class MeetingCreate(BaseModel):
    title: str
    start_time: datetime
    end_time: datetime
    category_id: int
    ignore_for_planing: bool = False

class MeetingUpdate(BaseModel):
    title: str
    start_time: datetime
    end_time: datetime
    category_id: int
    ignore_for_planing: bool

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