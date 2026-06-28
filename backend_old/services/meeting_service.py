from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from models.meeting import Meeting
from database import get_db

from schemas.meeting import MeetingCreate, MeetingRead, MeetingUpdate

def create_meeting(meeting: MeetingCreate, db: Session = Depends(get_db)) -> MeetingRead:
    db_meeting = Meeting(
        title=meeting.title,
        category_id=meeting.category_id,
        start_time=meeting.start_time,
        end_time=meeting.end_time,
        ignore_for_planing=meeting.ignore_for_planning
    )

    db.add(db_meeting)
    db.commit()
    db.refresh(db_meeting)

    return db_meeting

def get_meeting(meeting_id: int, db: Session = Depends(get_db)) -> MeetingRead:
    return db.query(Meeting).filter(Meeting.id == meeting_id).first()

""" def update_meeting(meeting_id: int, meeting: MeetingUpdate, db: Session = Depends(get_db)) -> MeetingRead:
    db_meeting = db.query(Meeting).filter(Meeting.id == meeting_id).first()

    if not db_meeting:
        return None

    db_meeting.title = meeting.title
    db_meeting.description = meeting.description
    db_meeting.start_time = meeting.start_time
    db_meeting.end_time = meeting.end_time

    db.commit()
    db.refresh(db_meeting)

    return db_meeting
 """

def update_meeting(meeting_id: int, meeting: MeetingUpdate, db: Session = Depends(get_db)):

    db_meeting = db.query(Meeting).filter(Meeting.id == meeting_id).first()

    if not db_meeting:
        raise HTTPException(status_code=404, detail="Meeting not found")

    update_data = meeting.model_dump(exclude_unset=True, exclude_none=True)

    for key, value in update_data.items():
        setattr(db_meeting, key, value)

    db.commit()
    db.refresh(db_meeting)

    return db_meeting

def delete_meeting(meeting_id: int, db: Session = Depends(get_db)) -> None:
    db_meeting = db.query(Meeting).filter(Meeting.id == meeting_id).first()

    if db_meeting:
        db.delete(db_meeting)
        db.commit()

def get_meetings(db: Session = Depends(get_db)) -> list[MeetingRead]:
    return db.query(Meeting).all()