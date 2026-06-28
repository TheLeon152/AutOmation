from dataclasses import dataclass
from typing import List

from domain.entities.task import Task
from domain.entities.time_slot import TimeSlot
from domain.entities.category import Category

@dataclass
class FocusBlock(TimeSlot):
    category: Category
    tasks: List[Task]

    def set_category(self, newCategory: Category):
        self.category = newCategory

    def add_task(self, newTask: Task):
        self.tasks.append(newTask)

    def remove_task(self, task: Task):
        self.tasks.remove()