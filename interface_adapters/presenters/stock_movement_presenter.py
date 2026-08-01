"""
Stock Movement Presenter

Formats stock movement data for presentation.
It transforms domain entities into a response suitable
for APIs, CLI applications, or user interfaces.
"""


class StockMovementPresenter:
    @staticmethod
    def present(movement):
        return {
            "id": movement.movement_id,
            "product_id": movement.product_id,
            "movement_type": movement.movement_type.value,
            "quantity": movement.quantity,
            "note": movement.note,
            "movement_date": movement.movement_date,
            }
