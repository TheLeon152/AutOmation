from sqlalchemy.orm import Session
from infrastructure.persistence.database import get_db
from infrastructure.persistence.models.category import Category, ContextSwitch
from domain.repositories.category_repository import CategoryRepository


class SQLCategoryRepository(CategoryRepository):

    def __init__(self, db: Session):
        self.db = db

    def create(self, category):
        obj = Category(name=category.name)
        self.db.add(obj)
        self.db.commit()
        self.db.refresh(obj)
        return obj

    def get_all(self):
        return self.db.query(Category).all()

    def delete(self, id: int):
        obj = self.db.query(Category).filter_by(id=id).first()
        if obj:
            self.db.delete(obj)
            self.db.commit()

    def set_context_switch(self, edge):
        # is there already an edge from the first one to the second one?
        edge_ = self.db.query(ContextSwitch).filter(
            ContextSwitch.from_id == edge.from_id,
            ContextSwitch.to_id == edge.to_id
        ).first()

        if edge_:
            edge_.weight = edge.value
            self.db.commit()
            self.db.refresh(edge_)
            return edge_
        else:
            db_edge = ContextSwitch(
                from_id=edge.from_id,
                to_id=edge.to_id,
                weight=edge.value
            )
            self.db.add(db_edge)
            self.db.commit()
            self.db.refresh(db_edge)


sqlCategoryRepo = SQLCategoryRepository(get_db())