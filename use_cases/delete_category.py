"""
Delete Category Use Case

Handles the application logic for deleting a category.
The repository is responsible for removing the data source entry.
"""


class DeleteCategory:

    def __init__(self, repository):
        self.repository = repository

    def execute(self, category_id: str):
        self.repository.delete(category_id)