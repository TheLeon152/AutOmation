from dataclasses import dataclass
from uuid import UUID

from domain.value_objects.conflict_type import ConflictType
from domain.value_objects.time_range import TimeRange

@dataclass(frozen=True)
class Conflict:
    type: ConflictType
    time_range: TimeRange

    # optional debugging / explainability
    source_id: UUID | None = None
    target_id: UUID | None = None

    message: str | None = None