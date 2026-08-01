"""
Product Entity

Represents a product managed by the inventory system.
It encapsulates the core business rules related to products, including
stock management and product validation. This entity is independent of
databases, frameworks, and external technologies.
"""

from dataclasses import dataclass, field
from datetime import datetime
import uuid


@dataclass
class Product:
    product_id: str
    name: str
    description: str
    sku: str
    quantity: int
    minimum_stock: int
    category_id: str
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        self._validate()

    def _validate(self):
        if not self.name.strip():
            raise ValueError("Product name cannot be empty.")
        if not self.sku.strip():
            raise ValueError("SKU cannot be empty.")
        if self.quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        if self.minimum_stock < 0:
            raise ValueError("Minimum stock cannot be negative.")

    def add_stock(self, quantity: int):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        self.quantity += quantity
        self.updated_at = datetime.now()

    def remove_stock(self, quantity: int):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")
        if quantity > self.quantity:
            raise ValueError("Insufficient stock.")
        self.quantity -= quantity
        self.updated_at = datetime.now()

@staticmethod
def generate_id():
    return str(uuid.uuid4())
