"""
Update Product Use Case

Handles the application logic for updating an existing product.
It applies business changes and delegates the persistence process
to the repository interface.
"""


class UpdateProduct:
    def __init__(self, repository):
        self.repository = repository

    def execute(self, product):
        self.repository.update(product)
        return product
