
from typing import List

from domain.value_objects.conflict_type import ConflictType
from domain.entities.conflict import Conflict
from domain.value_objects.time_range import TimeRange

class ConflictDetectionService:

    def __init__(
        self,
        working_hours_repo,
        meeting_repo,
        focus_block_repo,
    ):
        self.working_hours_repo = working_hours_repo
        self.meeting_repo = meeting_repo
        self.focus_block_repo = focus_block_repo

    def detect_conflicts(self, time_range: TimeRange) -> List[Conflict]:
        conflicts: list[Conflict] = []

        conflicts.extend(self._check_working_hours(time_range))
        conflicts.extend(self._check_meetings(time_range))
        conflicts.extend(self._check_focus_blocks(time_range))

        return conflicts
    
    def has_conflicts(self, time_range: TimeRange) -> bool:
        return len(self.detect_conflicts(time_range)) > 0
    
    def _check_working_hours(self, time_range: TimeRange) -> list[Conflict]:
        working_hours = self.working_hours_repo.list_all()

        if not any(
            wh.time_range.start <= time_range.start and
            wh.time_range.end >= time_range.end
            for wh in working_hours
        ):
            return [
                Conflict(
                    type=ConflictType.WORKING_HOURS,
                    time_range=time_range,
                    message="Outside working hours"
                )
            ]

        return []
    
    def _check_meetings(self, time_range: TimeRange) -> list[Conflict]:
        conflicts = []

        for meeting in self.meeting_repo.list_all():
            if meeting.time_range.overlaps(time_range):
                conflicts.append(
                    Conflict(
                        type=ConflictType.MEETING_OVERLAP,
                        time_range=time_range,
                        source_id=meeting.id,
                        message="Overlaps with meeting"
                    )
                )

        return conflicts
    
    def _check_focus_blocks(self, time_range: TimeRange) -> list[Conflict]:
        conflicts = []

        for block in self.focus_block_repo.list_all():
            if block.time_range.overlaps(time_range):
                conflicts.append(
                    Conflict(
                        type=ConflictType.FOCUS_BLOCK_OVERLAP,
                        time_range=time_range,
                        source_id=block.id,
                        message="Overlaps with focus block"
                    )
                )

        return conflicts