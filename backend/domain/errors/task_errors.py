# domain/errors/task_errors.py

from domain.errors.base import DomainError


class EmptyTaskTitleError(DomainError):
    pass


class InvalidTaskDurationError(DomainError):
    pass


class TaskAlreadyCompletedError(DomainError):
    pass


class TaskNotFoundError(DomainError):
    pass