from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

class FocusBlock(Base):
    __tablename__ = "focus_blocks"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    start_time: Mapped[datetime] = mapped_column(
        DateTime,
        index=True
    )

    end_time: Mapped[datetime] = mapped_column(
        DateTime,
        index=True
    )

    task_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("tasks.id")
    )

    task = relationship("Task", back_populates="focus_blocks")