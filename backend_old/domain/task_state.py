from abc import ABC, abstractmethod

from models.tasks import TaskStatus

class TaskState(ABC):

    @abstractmethod
    def start(self, task):
        pass

    @abstractmethod
    def complete(self, task):
        pass

    @abstractmethod
    def block(self, task):
        pass

class OpenState(TaskState):

    def start(self, task):
        task.status = TaskStatus.IN_PROGRESS

    def complete(self, task):
        raise Exception("Cannot complete task before starting")

    def block(self, task):
        task.status = TaskStatus.BLOCKED

class InProgressState(TaskState):

    def start(self, task):
        raise Exception("Task already in progress")

    def complete(self, task):
        task.status = TaskStatus.DONE
        task.estimated_progress = 1.0

    def block(self, task):
        task.status = TaskStatus.BLOCKED

class BlockedState(TaskState):

    def start(self, task):
        task.status = TaskStatus.IN_PROGRESS

    def complete(self, task):
        raise Exception("Blocked task cannot be completed")

    def block(self, task):
        raise Exception("Task already blocked")
    
class DoneState(TaskState):

    def start(self, task):
        raise Exception("Done task cannot restart")

    def complete(self, task):
        raise Exception("Task already done")

    def block(self, task):
        raise Exception("Done task cannot be blocked")