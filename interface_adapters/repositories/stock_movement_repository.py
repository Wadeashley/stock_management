"""
Stock Movement Repository Interface

Defines the contract for stock movement persistence operations.
It separates the business rules from the underlying storage technology.
"""

from abc import ABC, abstractmethod
from entities.stock_movement import StockMovement


class StockMovementRepository(ABC):

    @abstractmethod
    def save(self, movement: StockMovement):
        pass

    @abstractmethod
    def update(self, movement: StockMovement):
        pass

    @abstractmethod
    def delete(self, movement_id: str):
        pass

    @abstractmethod
    def get_by_id(self, movement_id: str):
        pass

    @abstractmethod
    def get_all(self):
        pass
