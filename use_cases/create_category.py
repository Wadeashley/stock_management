"""
Create Category Use Case

Handles the application logic for creating a new category.
It validates the entity and delegates the persistence operation
to the repository interface.
"""

from entities.category import Category


class CreateCategory:

    def __init__(self, repository):
        self.repository = repository

    def execute(self, name: str, description: str):
        category = Category(
            category_id=Category.generate_id(),
            name=name,
            description=description,
            )
        self.repository.save(category)
        return category
