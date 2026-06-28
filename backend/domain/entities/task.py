# domain/models/task.py

from dataclasses import dataclass
from datetime import timedelta
from uuid import UUID
from domain.value_objects.entity_name import EntityName
from domain.entities.category import Category
from domain.errors.task_errors import EmptyTaskTitleError, InvalidTaskDurationError, TaskAlreadyCompletedError
from domain.value_objects.priority import Priority
from domain.value_objects.task_status import TaskStatus


@dataclass
class Task:
    id: UUID
    title: EntityName
    duration: timedelta
    priority: Priority
    status: TaskStatus
    category: Category

    def __post_init__(self):
        if not self.title:
            raise EmptyTaskTitleError()

        if self.duration.total_seconds() <= 0:
            raise InvalidTaskDurationError()
        
    def complete(self):
        if self.status == TaskStatus.DONE:
            raise TaskAlreadyCompletedError()
        self.status = TaskStatus.DONE