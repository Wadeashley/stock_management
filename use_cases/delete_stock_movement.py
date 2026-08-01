"""
Delete Stock Movement Use Case

Handles the application logic for deleting a stock movement.
It delegates the removal operation to the repository interface
without depending on a specific database implementation.
"""


class DeleteStockMovement:

    def __init__(self, repository):
        self.repository = repository

    def execute(self, movement_id: str):
        self.repository.delete(movement_id)
