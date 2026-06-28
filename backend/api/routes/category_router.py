from fastapi import APIRouter
from fastapi import Depends

from application.services.category_service import CategoryService

from api.dependencies.category import get_category_service

from schemas.context_switch import SetContextSwitch
from schemas.category import CategoryCreate, CategoryRead

router = APIRouter(
    prefix="/categories",
    tags=["categories"],
)

@router.post("/", response_model=CategoryRead)
def create_category_endpoint(
    category: CategoryCreate,
    service: CategoryService = Depends(get_category_service)
):
    return service.create_category(category)

@router.get("/", response_model=list[CategoryRead])
def get_categories_endpoint(service: CategoryService = Depends(get_category_service)) -> list[CategoryRead]:
    return service.get_categories()

@router.delete("/{category_id}")
def delete_category_endpoint(
    category_id: int,
    service: CategoryService = Depends(get_category_service)
):
    service.delete_category(category_id)

@router.post("/context-switch")
def set_context_switch_endpoint(
    edge: SetContextSwitch,
    service: CategoryService = Depends(get_category_service)
):
    service.set_context_switch(edge)