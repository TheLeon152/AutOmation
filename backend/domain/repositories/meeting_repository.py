from abc import ABC, abstractmethod
from uuid import UUID
from typing import List, Optional

from domain.entities.meeting import Meeting


class MeetingRepository(ABC):

    @abstractmethod
    def add(self, meeting: Meeting) -> Meeting:
        pass

    @abstractmethod
    def get_by_id(self, meeting_id: UUID) -> Optional[Meeting]:
        pass

    @abstractmethod
    def list_all(self) -> List[Meeting]:
        pass

    @abstractmethod
    def update(self, meeting: Meeting) -> Meeting:
        pass

    @abstractmethod
    def delete(self, meeting_id: UUID) -> None:
        pass