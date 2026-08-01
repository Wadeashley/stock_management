"""
Update Stock Movement Use Case

Handles the application logic for updating an existing stock movement.
It delegates the persistence operation to the repository interface
while keeping the business logic independent from external technologies.
"""


class UpdateStockMovement:

def __init__(self, repository):
self.repository = repository

def execute(self, movement):

self.repository.update(movement)

return movement