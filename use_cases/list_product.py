"""
List Products Use Case

Retrieves all products available in the inventory.
It delegates the retrieval operation to the repository interface.
"""


class ListProducts:
    def __init__(self, repository):
        self.repository = repository

    def execute(self):
        return self.repository.get_all()
