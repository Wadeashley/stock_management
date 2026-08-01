"""
Get Stock Movement Use Case

Retrieves a stock movement using its unique identifier.
It isolates the application layer from the persistence mechanism.
"""


class GetStockMovement:

    def __init__(self, repository):
        self.repository = repository

    def execute(self, movement_id: str):

        return self.repository.get_by_id(movement_id)