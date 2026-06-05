from sqlalchemy import Integer, String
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
        back_populates="category"
    )

    meetings: Mapped[list["Meeting"]] = relationship(
        "Meeting",
        back_populates="category"
    )