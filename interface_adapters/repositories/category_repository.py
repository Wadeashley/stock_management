"""
Category Repository Interface

Defines the contract for category persistence operations.
It allows the application layer to remain independent from
any specific database implementation.
"""

from abc import ABC, abstractmethod
from entities.category import Category


class CategoryRepository(ABC):

    @abstractmethod
    def save(self, category: Category):
        pass

    @abstractmethod
    def update(self, category: Category):
        pass