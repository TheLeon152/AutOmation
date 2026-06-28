from abc import ABC, abstractmethod
from sqlalchemy.orm import Session
from models.tasks import Task
from schemas.tasks import TaskCreate


class TaskRepository(ABC):

    @abstractmethod
    def get_by_id(self, task_id: int) -> Task | None:
        pass

    @abstractmethod
    def get_all(self) -> list[Task]:
        pass

    @abstractmethod
    def create(self, task: Task) -> Task:
        pass

    @abstractmethod
    def delete(self, task: Task) -> None:
        pass

class SqlTaskRepository(TaskRepository):

    def get_all(self, db: Session):
        return db.query(Task).all()

    def get_by_id(self, task_id: int, db: Session):
        return (
            db.query(Task)
            .filter(Task.id == task_id)
            .first()
        )

    def create(self, task_data: TaskCreate, db: Session):
        task = Task(**task_data.model_dump())

        db.add(task)
        db.commit()
        db.refresh(task)

        return task

    def update(self, task: Task, db: Session):
        db.commit()
        db.refresh(task)

        return task

    def delete(self, task: Task, db: Session):
        db.delete(task)
        db.commit()