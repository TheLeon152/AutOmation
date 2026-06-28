
from abc import ABC, abstractmethod


class CategoryRepository(ABC):

    @abstractmethod
    def create(self, category): ...
    
    @abstractmethod
    def get_all(self): ...

    @abstractmethod
    def delete(self, id: int): ...

    @abstractmethod
    def set_context_switch(self, edge): ...