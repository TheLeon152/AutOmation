from fastapi import Depends
from sqlalchemy.orm import Session
from models.focus_block import FocusBlock

from schemas.focus_block import FocusBlockCreate, FocusBlockRead

from database import get_db

def create_focus_block(focus_block: FocusBlockCreate, db: Session = Depends(get_db)) -> FocusBlockRead:
    db_focus_block = FocusBlock(
        task_id=focus_block.task_id,
        start_time=focus_block.start_time,
        end_time=focus_block.end_time,
    )

    db.add(db_focus_block)
    db.commit()
    db.refresh(db_focus_block)

    return db_focus_block

def get_focus_block(focus_block_id: int, db: Session = Depends(get_db)) -> FocusBlockRead:
    return db.query(FocusBlock).filter(FocusBlock.id == focus_block_id).first()

def update_focus_block(focus_block_id: int, focus_block: FocusBlockCreate, db: Session = Depends(get_db)) -> FocusBlockRead:
    db_focus_block = db.query(FocusBlock).filter(FocusBlock.id == focus_block_id).first()

    if not db_focus_block:
        return None

    db_focus_block.task_id = focus_block.task_id
    db_focus_block.start_time = focus_block.start_time
    db_focus_block.end_time = focus_block.end_time

    db.commit()
    db.refresh(db_focus_block)

    return db_focus_block

def delete_focus_block(focus_block_id: int, db: Session = Depends(get_db)) -> None:
    db_focus_block = db.query(FocusBlock).filter(FocusBlock.id == focus_block_id).first()

    if db_focus_block:
        db.delete(db_focus_block)
        db.commit()

def get_focus_blocks(db: Session = Depends(get_db)) -> list[FocusBlockRead]:
    return db.query(FocusBlock).all()