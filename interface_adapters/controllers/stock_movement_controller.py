"""
Stock Movement Controller

Receives inventory movement requests and forwards them
to the corresponding use case. It acts as a bridge between
the external layer and the application layer.
"""


class StockMovementController:

    def __init__(self, use_case):
        self.use_case = use_case

    def handle(self, *args, **kwargs):
        return self.use_case.execute(*args, **kwargs)