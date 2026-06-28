from dataclasses import dataclass
from uuid import UUID

@dataclass
class ContextSwitch:
    from_category: UUID
    to_category: UUID
    cost: float