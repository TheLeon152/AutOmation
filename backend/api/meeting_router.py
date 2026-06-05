from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.meeting import MeetingCreate, MeetingRead
from services import meeting_service
from database import get_db

router = APIRouter(
    prefix="/meetings",
    tags=["meetings"]
)

@router.post("/")
def create_meeting(meeting: MeetingCreate, db: Session = Depends(get_db)):
    db_meeting = meeting_service.create_meeting(meeting, db)

    return db_meeting

@router.get("/")
def get_meetings(db: Session = Depends(get_db)) -> list[MeetingRead]:
    return meeting_service.get_meetings(db)

@router.get("/{meeting_id}")
def get_meeting(meeting_id: int, db: Session = Depends(get_db)) -> MeetingRead:
    meeting = meeting_service.get_meeting(meeting_id, db)

    if meeting is None:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return meeting

@router.put("/{meeting_id}")
def update_meeting(meeting_id: int, meeting: MeetingCreate, db: Session = Depends(get_db)) -> MeetingRead:
    updated_meeting = meeting_service.update_meeting(meeting_id, meeting, db)

    if updated_meeting is None:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return updated_meeting

@router.delete("/{meeting_id}")
def delete_meeting(meeting_id: int, db: Session = Depends(get_db)):
    deleted = meeting_service.delete_meeting(meeting_id, db)

    if deleted is None:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return {"detail": "Meeting deleted successfully"}