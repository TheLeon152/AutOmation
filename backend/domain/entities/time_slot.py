
from dataclasses import dataclass
from uuid import UUID

from domain.value_objects.time_range import TimeRange

@dataclass
class TimeSlot:
    id: UUID
    time_range: TimeRange

    def overlaps(self, other: "TimeSlot") -> bool:
        return self.time_range.overlaps(other.time_range)