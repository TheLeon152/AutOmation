from dataclasses import dataclass

from domain.errors.category_errors import EmptyCategoryNameError

@dataclass()
class EntityName:
    value: str

    def __post_init__(self):
        if not self.value.strip():
            raise EmptyCategoryNameError()
        
    def rename(self, new_name):
        self.value = new_name