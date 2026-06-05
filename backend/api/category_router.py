from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session

from database import get_db

from schemas.category import CategoryCreate, CategoryRead

from services.category_service import create_category, get_categories

router = APIRouter(
    prefix="/categories",
    tags=["categories"],
)

@router.post("/", response_model=CategoryRead)
def create_category_endpoint(category: CategoryCreate, db: Session = Depends(get_db)) -> CategoryRead:
    db_category = create_category(db, category)
    return db_category

@router.get("/", response_model=list[CategoryRead])
def get_categories_endpoint(db: Session = Depends(get_db)) -> list[CategoryRead]:
    categories = get_categories(db)
    return categories