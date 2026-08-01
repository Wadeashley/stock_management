"""
Create Stock Movement Use Case

Handles the application logic for creating a new stock movement.
It creates a valid StockMovement entity and delegates the persistence
operation to the repository interface.
"""

from entities.stock_movement import StockMovement


class CreateStockMovement:

    def __init__(self, repository):
        self.repository = repository

    def execute(
            self,
            product_id: str,
            movement_type,
            quantity: int,
            note: str,
            ):

         movement = StockMovement(
             movement_id=StockMovement.generate_id(),
             product_id=product_id,
             movement_type=movement_type,
             quantity=quantity,
             note=note,
             )

         self.repository.save(movement)

         return movement
