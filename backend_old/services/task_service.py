from fastapi import Depends
from sqlalchemy.orm import Session
from domain.task_state_factory import TaskStateFactory
from database import get_db

from models.tasks import Task
from schemas.tasks import TaskCreate, TaskUpdate


def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = Task(
        title=task.title,
        description=task.description,
        deadline=task.deadline,
        estimated_progress=task.estimated_progress,
        cognitive_load=task.cognitive_load,
        estimated_time_minutes=task.estimated_time_minutes,
        category_id=task.category_id,

        priority=task.priority,
        status=task.status,
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task

def get_tasks(db: Session = Depends(get_db)) -> list[Task]:
    return db.query(Task).all()

def get_task(task_id: int, db: Session = Depends(get_db)):
    return db.query(Task).filter(Task.id == task_id).first()

def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if not task:
        return None  # später: Exception

    db.delete(task)
    db.commit()

    return task

def update_task(task_id: int, data: TaskUpdate, db: Session = Depends(get_db)):
    task = get_task(task_id, db)

    if not task:
        return None

    if data.title is not None:
        task.title = data.title

    if data.description is not None:
        task.description = data.description

    if data.deadline is not None:
        task.deadline = data.deadline

    if data.estimated_progress is not None:
        task.estimated_progress = data.estimated_progress

    if data.cognitive_load is not None:
        task.cognitive_load = data.cognitive_load

    if data.estimated_time_minutes is not None:
        task.estimated_time_minutes = data.estimated_time_minutes

    if data.category_id is not None:
        task.category_id = data.category_id

    if data.priority is not None:
        task.priority = data.priority

    if data.status is not None:
        task.status = data.status

    db.commit()
    db.refresh(task)

    return task


def complete_task(task_id: int, db: Session = Depends(get_db)):
    task = task_repository.get_by_id(task_id, db)

    state = TaskStateFactory.from_status(task.status)

    state.complete(task)

    db.commit()

    return task