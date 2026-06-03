from sqlalchemy import Integer, Time
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

class WorkingHours(Base):
    __tablename__ = "working_hours"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    day_of_week: Mapped[int] = mapped_column(
        Integer,
        index=True
    )

    start_time: Mapped[Time] = mapped_column(
        Time,
        index=True
    )

    end_time: Mapped[Time] = mapped_column(
        Time,
        index=True
    )