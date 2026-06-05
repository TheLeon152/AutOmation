from pydantic import BaseModel

class CategoryBase(BaseModel):
    name: str

class CategoryRead(BaseModel):
    id: int
    name: str

    model_config = {
        "from_attributes": True
    }

    """ class Config:
        orm_mode = True """
    
class CategoryCreate(CategoryBase):
    pass