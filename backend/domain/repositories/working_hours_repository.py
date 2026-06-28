from abc import ABC, abstractmethod
from uuid import UUID
from typing import List, Optional

from domain.entities.working_hours import WorkingHours


class WorkingHoursRepository(ABC):

    @abstractmethod
    def add(self, task: WorkingHours) -> WorkingHours:
        pass

    @abstractmethod
    def get_by_id(self, working_hours_id: UUID) -> Optional[WorkingHours]:
        pass

    @abstractmethod
    def list_all(self) -> List[WorkingHours]:
        pass

    @abstractmethod
    def delete(self, task_id: UUID) -> None:
        pass