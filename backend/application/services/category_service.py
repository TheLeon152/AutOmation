

class CategoryService:

    def __init__(self, repo):
        self.repo = repo

    def create_category(self, category):
        return self.repo.create(category)

    def get_categories(self):
        return self.repo.get_all()

    def delete_category(self, category_id: int):
        return self.repo.delete(category_id)

    def set_context_switch(self, edge):
        return self.repo.set_context_switch(edge)