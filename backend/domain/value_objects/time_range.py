from dataclasses import dataclass
import datetime

from domain.errors.time_errors import InvalidTimeRangeError

@dataclass(frozen=True)
class TimeRange:
    start: datetime
    end: datetime

    def __post_init__(self):
        if self.start >= self.end:
            raise InvalidTimeRangeError()
        
    @property
    def duration(self):
        return self.end - self.start

    def overlaps(self, other: "TimeRange") -> bool:
        return self.start < other.end and other.start < self.end