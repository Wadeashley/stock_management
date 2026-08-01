"""
List Stock Movements Use Case

Retrieves all stock movements stored in the system.
It delegates the retrieval operation to the repository interface
without containing persistence logic.
"""


class ListStockMovements:

    def __init__(self, repository):
        self.repository = repository

    def execute(self):
        return self.repository.get_all()