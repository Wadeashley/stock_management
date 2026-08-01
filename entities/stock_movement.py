"""
Stock Movement Entity

Represents a stock transaction performed on a product.
It records inventory movements such as stock additions and removals
while enforcing the business rules related to inventory operations.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
import uuid


class MovementType(Enum):
    IN = "IN"
    OUT = "OUT"


@dataclass
class StockMovement:
    movement_id: str
    product_id: str
    movement_type: MovementType
    quantity: int
    note: str
    movement_date: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        self._validate()

    def _validate(self):
        if self.quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

@staticmethod
def generate_id():
    return str(uuid.uuid4())
