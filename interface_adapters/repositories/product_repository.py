"""
Product Repository Interface

Defines the contract for product persistence operations.
Any database implementation must follow this interface to ensure
the application remains independent of external technologies.
"""

from abc import ABC, abstractmethod
from entities.product import Product


class ProductRepository(ABC):

    @abstractmethod
    def save(self, product: Product):
        pass

    @abstractmethod
    def update(self, product: Product):
        pass
