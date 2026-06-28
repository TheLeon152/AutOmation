from datetime import datetime
from sqlalchemy import Integer, String, DateTime, ForeignKey, Boolean

from sqlalchemy.orm import Mapped, mapped_column, relationship

from database import Base

class Meeting(Base):
    __tablename__ = "meetings"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String,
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

    category_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("categories.id")
    )

    ignore_for_planning: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    category = relationship("Category", back_populates="meetings")