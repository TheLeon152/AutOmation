from fastapi import Depends
from sqlalchemy.orm import Session
from database import get_db

from models.tasks import Task
from schemas.tasks import TaskCreate


def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = Task(
        title=task.title,
        description=task.description,
        deadline=task.deadline,
        estimated_progress=task.estimated_progress,
        cognitave_load=task.cognitave_load,
        estimated_time=task.estimated_time,
        category_id=task.category_id,
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task

def get_tasks(db: Session = Depends(get_db)) -> list[Task]:
    return db.query(Task).all()

def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task:
        db.delete(task)
        db.commit()