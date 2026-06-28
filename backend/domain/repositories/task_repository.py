from abc import ABC, abstractmethod
from uuid import UUID
from typing import List, Optional

from domain.entities.task import Task


class TaskRepository(ABC):

    @abstractmethod
    def add(self, task: Task) -> Task:
        pass

    @abstractmethod
    def get_by_id(self, task_id: UUID) -> Optional[Task]:
        pass

    @abstractmethod
    def list_all(self) -> List[Task]:
        pass

    @abstractmethod
    def delete(self, task_id: UUID) -> None:
        pass