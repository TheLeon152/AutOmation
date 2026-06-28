from sqlalchemy import Column, Integer, Time, UniqueConstraint

from database import Base

class WorkingHours(Base):
    __tablename__ = "working_hours"
    __table_args__ = (
        UniqueConstraint("weekday", name="uq_working_hours_weekday"),
    )

    id = Column(Integer, primary_key=True, index=True)

    weekday = Column(Integer, index=True, nullable=False)  # 0-4 (Mo–Fr)

    start_time = Column(Time, nullable=False)
    end_time = Column(Time, nullable=False)