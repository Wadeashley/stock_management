"""
Category Entity

Represents a category used to organize products in the inventory.
It contains the business rules related to categories and guarantees
the integrity of category information throughout the application.
"""

from dataclasses import dataclass, field
from datetime import datetime
import uuid


@dataclass
class Category: 
    category_id: str
    name: str
    description: str
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        self._validate()

    def _validate(self):
        if not self.name.strip():
            raise ValueError("Category name cannot be empty.")

    def update_name(self, new_name: str):
        if not new_name.strip():
            raise ValueError("Category name cannot be empty.")
        self.name = new_name
        self.updated_at = datetime.now()

    def update_description(self, description: str):
        self.description = description
        self.updated_at = datetime.now()

        @staticmethod
        def generate_id():
            return str(uuid.uuid4())
