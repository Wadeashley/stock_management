"""
PostgreSQL Stock Movement Repository

Implements the StockMovementRepository interface using PostgreSQL.
It stores and retrieves inventory movement records from the database.
"""

from interface_adapters.repositories.stock_movement_repository import (
StockMovementRepository
)


class PostgreSQLStockMovementRepository(StockMovementRepository):

    def __init__(self, connection):
        self.connection = connection

    def save(self, movement):
        cursor = self.connection.cursor()

        cursor.execute(
            """
            INSERT INTO stock_movements
            (movement_id,
            product_id,
            movement_type,
            quantity,
            note,
            movement_date)
            VALUES (%s,%s,%s,%s,%s,%s)
            """,
            (
                movement.movement_id,
                movement.product_id,
                movement.movement_type.value,
                movement.quantity,
                movement.note,
                movement.movement_date
                )
        )

        self.connection.commit()
        cursor.close()

    def update(self):
        pass

    def delete(self):
        pass
    def get_by_id(self):
        pass

    def get_all(self):
        pass
