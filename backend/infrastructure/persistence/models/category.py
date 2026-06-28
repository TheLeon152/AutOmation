from sqlalchemy import ForeignKey, Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.meeting import Meeting
from models.tasks import Task
from database import Base

class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, unique=True, index=True)

    tasks: Mapped[list["Task"]] = relationship(
        "Task",
        back_populates="category",
        passive_deletes=True
    )

    meetings: Mapped[list["Meeting"]] = relationship(
        "Meeting",
        back_populates="category"
    )

class ContextSwitch(Base):
    __tablename__ = "contextswitch"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    from_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id"),
        index=True
    )

    to_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id"),
        index=True
    )

    weight: Mapped[float] = mapped_column(Float)