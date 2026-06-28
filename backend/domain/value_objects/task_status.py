
from enum import Enum

class TaskStatus(Enum):
    OPEN = 1
    IN_PROGRESS = 2
    DONE = 3
    BLOCKED = 4