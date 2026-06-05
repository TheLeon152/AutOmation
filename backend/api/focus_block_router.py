from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from schemas.focus_block import FocusBlockCreate, FocusBlockRead, FocusBlockRead
from services import focus_block_service
from database import get_db

router = APIRouter(
    prefix="/focus-blocks",
    tags=["focus-blocks"]
)

@router.post("/")
def create_focus_block(focus_block: FocusBlockCreate, db: Session = Depends(get_db)):
    db_focus_block = focus_block_service.create_focus_block(focus_block, db)

    return db_focus_block

@router.get("/")
def get_focus_blocks(db: Session = Depends(get_db)) -> list[FocusBlockRead]:
    return focus_block_service.get_focus_blocks(db)

@router.get("/{focus_block_id}")
def get_focus_block(focus_block_id: int, db: Session = Depends(get_db)) -> FocusBlockRead:
    focus_block = focus_block_service.get_focus_block(focus_block_id, db)

    if focus_block is None:
        raise HTTPException(status_code=404, detail="Focus block not found")

    return focus_block

@router.put("/{focus_block_id}")
def update_focus_block(focus_block_id: int, focus_block: FocusBlockCreate, db: Session = Depends(get_db)) -> FocusBlockRead:
    updated_focus_block = focus_block_service.update_focus_block(focus_block_id, focus_block, db)

    if updated_focus_block is None:
        raise HTTPException(status_code=404, detail="Focus block not found")

    return updated_focus_block

@router.delete("/{focus_block_id}")
def delete_focus_block(focus_block_id: int, db: Session = Depends(get_db)):
    deleted = focus_block_service.delete_focus_block(focus_block_id, db)

    if deleted is None:
        raise HTTPException(status_code=404, detail="Focus block not found")

    return {"detail": "Focus block deleted successfully"}