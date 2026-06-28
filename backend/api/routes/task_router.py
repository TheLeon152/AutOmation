from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from services import task_service
from database import get_db
from models.tasks import Task
from schemas.tasks import TaskCreate, TaskRead

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

@router.post("/", response_model=TaskRead)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = task_service.create_task(task, db)

    return db_task

@router.get("/", response_model=list[TaskRead])
def get_tasks(db: Session = Depends(get_db)) -> list[TaskRead]:
    return task_service.get_tasks(db)

@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task_service.delete_task(task_id, db)