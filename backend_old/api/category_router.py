from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from schemas.context_switch import SetContextSwitch
from database import get_db

from schemas.category import CategoryCreate, CategoryRead

from services.category_service import create_category, get_categories, delete_category, set_context_switch

router = APIRouter(
    prefix="/categories",
    tags=["categories"],
)

@router.post("/", response_model=CategoryRead)
def create_category_endpoint(category: CategoryCreate, db: Session = Depends(get_db)) -> CategoryRead:
    db_category = create_category(category, db)
    return db_category

@router.get("/", response_model=list[CategoryRead])
def get_categories_endpoint(db: Session = Depends(get_db)) -> list[CategoryRead]:
    categories = get_categories(db)
    return categories

@router.delete("/{category_id}")
def delete_category_endpoint(category_id: int, db: Session = Depends(get_db)):
    delete_category(category_id, db)

@router.post("/context-switch")
def set_context_switch_endpoint(edge: SetContextSwitch, db: Session = Depends(get_db)):
    set_context_switch(edge, db)