from datetime import datetime
import enum

from sqlalchemy import Enum, Integer, String, DateTime, ForeignKey, Float

from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.focus_block import FocusBlock
from database import Base

class TaskPriority(enum.IntEnum):
    LOW = 0
    MEDIUM = 1
    HIGH = 2
    URGENT = 3

class TaskStatus(enum.Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    DONE = "done"
    BLOCKED = "blocked"

class Task(Base):
    __tablename__ = "tasks"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String,
        index=True
    )

    description: Mapped[str | None] = mapped_column(
        String,
        index=True,
        nullable=True
    )

    deadline: Mapped[datetime | None] = mapped_column(
        DateTime,
        index=True,
        nullable=True
    )

    estimated_progress: Mapped[float | None] = mapped_column(
        Float,
        default=0.0,
        nullable=True
    )

    cognitive_load: Mapped[float | None] = mapped_column(
        Float,
        default=0.0,
        nullable=True
    )

    estimated_time: Mapped[float | None] = mapped_column(
        Float,
        default=0.0,
        nullable=True
    )

    priority: Mapped[TaskPriority] = mapped_column(
        Enum(TaskPriority),
        default=TaskPriority.MEDIUM,
        nullable=False
    )

    status: Mapped[TaskStatus] = mapped_column(
        Enum(TaskStatus),
        default=TaskStatus.OPEN,
        nullable=False
    )

    category_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("categories.id", ondelete="SET NULL"),
        nullable=True
    )

    category = relationship("Category", back_populates="tasks")
    focus_blocks: Mapped[list["FocusBlock"]] = relationship(
        "FocusBlock",
        back_populates="task"
    )