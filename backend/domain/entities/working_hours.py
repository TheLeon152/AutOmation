from dataclasses import dataclass

from domain.value_objects.time_range import TimeRange
from domain.value_objects.weekday import Weekday

@dataclass
class WorkingHours:
    weekday: Weekday
    time_range: TimeRange