from fastapi import Depends
from sqlalchemy.orm import Session

from infrastructure.persistence.database import get_db
from infrastructure.persistence.repositories.sql_category_repository import SQLCategoryRepository
from application.services.category_service import CategoryService


def get_category_service(db: Session = Depends(get_db)) -> CategoryService:
    repo = SQLCategoryRepository(db)
    return CategoryService(repo)