from abc import ABC, abstractmethod
from uuid import UUID
from typing import List

from domain.entities.context_switch import ContextSwitch


class ContextSwitchRepository(ABC):

    @abstractmethod
    def set_cost(self, from_id: UUID, to_id: UUID, cost: float) -> None:
        pass

    @abstractmethod
    def get_cost(self, from_id: UUID, to_id: UUID) -> float:
        pass

    @abstractmethod
    def get_all(self) -> List[ContextSwitch]:
        pass