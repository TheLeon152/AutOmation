
from uuid import UUID

from domain.repositories.context_switch_repository import ContextSwitchRepository

class ContextSwitchService:

    def __init__(self, repo: ContextSwitchRepository):
        self.repo = repo
        self._matrix: dict[tuple[UUID, UUID], float] = {}
        self._load()

    def _load(self):
        for cs in self.repo.get_all():
            self._matrix[(cs.from_category, cs.to_category)] = cs.cost

    def cost(self, from_category: UUID, to_category: UUID) -> float:
        """
        Returns switching cost between two categories.
        """

        if from_category == to_category:
            return 0.0

        return self._matrix.get((from_category, to_category), 1.0)
    
    def set_cost(self, a: UUID, b: UUID, cost: float):
        self._matrix[(a, b)] = cost
        self.repo.set_cost(a, b, cost)
    
    def sequence_cost(self, categories: list[UUID]) -> float:
        """
        Cost for a full category sequence.
        """

        total = 0.0

        for i in range(len(categories) - 1):
            total += self.cost(categories[i], categories[i + 1])

        return total