"""
Delete Product Use Case

Handles the application logic for deleting a product.
It delegates the removal operation to the repository interface
without depending on a specific database technology.
"""


class DeleteProduct:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, product_id: str):
        self.repository.delete(product_id)
