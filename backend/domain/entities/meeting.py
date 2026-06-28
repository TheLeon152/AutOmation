from dataclasses import dataclass

from domain.value_objects.entity_name import EntityName
from domain.errors.meeting_errors import EmptyMeetingTitleError
from domain.entities.time_slot import TimeSlot
from domain.entities.category import Category


@dataclass
class Meeting(TimeSlot):
    title: EntityName
    category: Category

    def __post_init__(self):
        if not self.title:
            raise EmptyMeetingTitleError()