from fastapi import Depends
from sqlalchemy.orm import Session

from schemas.context_switch import SetContextSwitch
from database import get_db
from models.category import Category, ContextSwitch
from schemas.category import CategoryCreate

def create_category(category: CategoryCreate, db: Session = Depends(get_db)) -> Category:
    db_category = Category(name=category.name)
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def get_categories(db: Session = Depends(get_db)) -> list[Category]:
    return db.query(Category).all()

def delete_category(category_id: int, db: Session = Depends(get_db)):
    task = db.query(Category).filter(Category.id == category_id).first()

    if task:
        print("ABOUT TO DELETE")
        print("TASK:")
        print(task)
        db.delete(task)
        db.commit()
        print("DELETED")

def set_context_switch(edge: SetContextSwitch, db: Session = Depends(get_db)):
    # is there already an edge from the first one to the second one?
    edge_ = db.query(ContextSwitch).filter(
        ContextSwitch.from_id == edge.from_id,
        ContextSwitch.to_id == edge.to_id
    ).first()

    if edge_:
        edge_.weight = edge.value
        db.commit()
        db.refresh(edge_)
        return edge_
    else:
        db_edge = ContextSwitch(
            from_id=edge.from_id,
            to_id=edge.to_id,
            weight=edge.value
        )
        db.add(db_edge)
        db.commit()
        db.refresh(db_edge)