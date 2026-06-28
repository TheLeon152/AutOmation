from datetime import datetime
from typing import List

from domain.value_objects.time_range import TimeRange


class AvailabilityService:

    def __init__(
        self,
        working_hours_repo,
        meeting_repo,
        focus_block_repo,
    ):
        self.working_hours_repo = working_hours_repo
        self.meeting_repo = meeting_repo
        self.focus_block_repo = focus_block_repo

    def is_available(self, time_range: TimeRange) -> bool:
        # 1. Check working hours constraint
        if not self._within_working_hours(time_range):
            return False

        # 2. Check meetings
        if self._overlaps_meetings(time_range):
            return False

        # 3. Check focus blocks
        if self._overlaps_focus_blocks(time_range):
            return False

        return True
    
    def _within_working_hours(self, time_range: TimeRange) -> bool:
        working_hours = self.working_hours_repo.list_all()

        return any(
            wh.time_range.start <= time_range.start and
            wh.time_range.end >= time_range.end
            for wh in working_hours
        )
    
    def _overlaps_meetings(self, time_range: TimeRange) -> bool:
        meetings = self.meeting_repo.list_all()

        return any(
            m.time_range.overlaps(time_range)
            for m in meetings
        )
    
    def _overlaps_focus_blocks(self, time_range: TimeRange) -> bool:
        blocks = self.focus_block_repo.list_all()

        return any(
            b.time_range.overlaps(time_range)
            for b in blocks
        )
    
    def get_free_slots(self, candidate_slots: List[TimeRange]) -> List[TimeRange]:
        return [
            slot for slot in candidate_slots
            if self.is_available(slot)
        ]