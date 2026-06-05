from datetime import datetime

from sqlalchemy import Integer, String, DateTime, ForeignKey, Boolean, Float

from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.focus_block import FocusBlock
from database import Base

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

    description: Mapped[str] = mapped_column(
        String,
        index=True
    )

    deadline: Mapped[datetime | None] = mapped_column(
        DateTime,
        index=True,
        nullable=True
    )

    estimated_progress: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )

    cognitave_load: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )

    estimated_time: Mapped[float] = mapped_column(
        Float,
        default=0.0
    )

    category_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("categories.id")
    )

    category = relationship("Category", back_populates="tasks")
    focus_blocks: Mapped[list["FocusBlock"]] = relationship(
        "FocusBlock",
        back_populates="task"
    )