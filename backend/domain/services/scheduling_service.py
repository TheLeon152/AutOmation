

from typing import List, Tuple
from uuid import UUID

from domain.value_objects.time_range import TimeRange
from domain.entities.task import Task


class SchedulingService:

    def __init__(
        self,
        availability_service,
        conflict_service,
        context_switch_service,
    ):
        self.availability_service = availability_service
        self.conflict_service = conflict_service
        self.context_switch_service = context_switch_service

    def rank_slots(
        self,
        task: Task,
        candidate_slots: List[TimeRange],
        previous_category: UUID | None = None,
    ) -> List[Tuple[TimeRange, float]]:
        scored = []

        for slot in candidate_slots:

            # 1. Hard constraint check
            if not self.availability_service.is_available(slot):
                continue

            conflicts = self.conflict_service.detect_conflicts(slot)

            # harte Konflikte eliminieren
            if any(c.type in ["meeting_overlap", "working_hours"] for c in conflicts):
                continue

            # 2. Soft cost calculation
            score = 0.0

            # Conflict penalty (soft)
            score += len(conflicts) * 10.0

            # Context switch cost
            if previous_category:
                score += self.context_switch_service.cost(
                    previous_category,
                    task.category
                )

            # Optional: Favor long uninterrupted blocks
            score -= slot.end.timestamp() - slot.start.timestamp()

            scored.append((slot, score))

        # lower score = better
        return sorted(scored, key=lambda x: x[1])

    def find_best_slot(
        self,
        task: Task,
        candidate_slots: List[TimeRange],
        previous_category: UUID | None = None,
    ) -> TimeRange | None:

        ranked = self.rank_slots(task, candidate_slots, previous_category)

        return ranked[0][0] if ranked else None