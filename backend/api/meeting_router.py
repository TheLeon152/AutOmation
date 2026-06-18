from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from models.meeting import Meeting
from schemas.meeting import MeetingCreate, MeetingRead, MeetingUpdate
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

@router.patch("/{meeting_id}")
def update_meeting(meeting_id: int, update: MeetingUpdate, db: Session = Depends(get_db)):
    print("in update Meeting")

    meeting = db.query(Meeting).filter(Meeting.id == meeting_id).first()

    if not meeting:
        print("did not find meeting")
        raise HTTPException(status_code=404, detail="Meeting not found")
    
    print("found meeting")
    
    update_data = update.model_dump(exclude_unset=True, exclude_none=True)

    for key, value in update_data.items():
        setattr(meeting, key, value)

    print("about to commit and refresh")

    db.commit()
    db.refresh(meeting)

    return meeting

@router.delete("/{meeting_id}")
def delete_meeting(meeting_id: int, db: Session = Depends(get_db)):
    deleted = meeting_service.delete_meeting(meeting_id, db)

    if deleted is None:
        raise HTTPException(status_code=404, detail="Meeting not found")

    return {"detail": "Meeting deleted successfully"}