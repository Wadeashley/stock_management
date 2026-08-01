"""
Get Category Use Case

Retrieves a category using its unique identifier.
It keeps the application independent from the persistence layer.
"""


class GetCategory:

    def __init__(self, repository):
     self.repository = repository

    def execute(self, category_id: str):
       return self.repository.get_by_id(category_id)