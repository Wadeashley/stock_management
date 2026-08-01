"""
List Categories Use Case

Retrieves all available categories from the repository.
It coordinates the operation without containing persistence logic.
"""


class ListCategories:
    def __init__(self, repository):
        self.repository = repository

    def execute(self):
        return self.repository.get_all()