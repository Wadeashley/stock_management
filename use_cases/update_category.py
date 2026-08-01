"""
Update Category Use Case

Handles the application logic for updating an existing category.
It delegates the persistence operation to the repository interface.
"""


class UpdateCategory:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, category):
        self.repository.update(category)
        return category
