
from domain.task_state import BlockedState, DoneState, InProgressState, OpenState
from models.tasks import TaskStatus


class TaskStateFactory:

    @staticmethod
    def from_status(status):
        mapping = {
            TaskStatus.OPEN: OpenState(),
            TaskStatus.IN_PROGRESS: InProgressState(),
            TaskStatus.BLOCKED: BlockedState(),
            TaskStatus.DONE: DoneState(),
        }
        return mapping[status]