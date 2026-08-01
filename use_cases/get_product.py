"""
Get Product Use Case

Retrieves a single product from the repository.
It isolates the application logic from the persistence layer.
"""


class GetProduct:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, product_id: str):
        return self.repository.get_by_id(product_id)