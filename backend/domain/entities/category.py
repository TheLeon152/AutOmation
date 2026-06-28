from dataclasses import dataclass
from uuid import UUID

from backend.domain.value_objects.entity_name import EntityName

@dataclass
class Category:
    id: UUID
    name: EntityName

    def rename(self, new_name):
        self.name.rename(new_name)