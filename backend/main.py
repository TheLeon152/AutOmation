from fastapi import FastAPI

from models import tasks
from database import engine, Base

from models import category, focus_block, working_hours, meeting

from api.task_router import router as task_router
from api.category_router import router as category_router
from api.focus_block_router import router as focus_block_router
from api.meeting_router import router as meeting_router

app = FastAPI()

app.include_router(task_router)
app.include_router(category_router)
app.include_router(focus_block_router)
app.include_router(meeting_router)

Base.metadata.create_all(bind=engine)