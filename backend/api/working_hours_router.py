from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from database import get_db
from models.working_hours import WorkingHours
from schemas.working_hours import WorkingHoursRead, WorkingHoursWeekUpdate

router = APIRouter(
    prefix="/working-hours",
    tags=["working-hours"]
)

@router.get("/")
def get_working_hours(db: Session = Depends(get_db)):
    rows = db.query(WorkingHours).all()

    week = {
        row.weekday: {
            "start_time": row.start_time,
            "end_time": row.end_time
        }
        for row in rows
    }

    return {"week": week}

""" {
  "week": {
    "0": { "start_time": "07:00", "end_time": "15:45" },
    "1": { "start_time": "07:00", "end_time": "15:45" },
    "2": { "start_time": "07:00", "end_time": "15:45" },
    "3": { "start_time": "07:00", "end_time": "15:45" },
    "4": { "start_time": "07:00", "end_time": "15:45" }
  }
} """
@router.put("/week")
def update_working_hours_week(
    payload: WorkingHoursWeekUpdate,
    db: Session = Depends(get_db)
):
    for weekday, day in payload.week.items():

        db_obj = (
            db.query(WorkingHours)
            .filter(WorkingHours.weekday == weekday)
            .first()
        )

        # UPDATE
        if db_obj:
            db_obj.start_time = day.start_time
            db_obj.end_time = day.end_time

        # INSERT
        else:
            db_obj = WorkingHours(
                weekday=weekday,
                start_time=day.start_time,
                end_time=day.end_time
            )
            db.add(db_obj)

    db.commit()

    return Response(status_code=204)