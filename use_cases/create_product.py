"""
Create Product Use Case

Handles the application logic for creating a new product.
It validates the input through the Product entity and delegates
the persistence operation to the repository interface.
"""

from entities.product import Product


class CreateProduct:
    def __init__(self, repository):
        self.repository = repository

    def execute(
            self,
            name: str,
            description: str,
            sku: str,
            quantity: int,
            minimum_stock: int,
            category_id: str,
            ):

         product = Product(
             product_id=Product.generate_id(),
             name=name,
             description=description,
             sku=sku,
             quantity=quantity,
             minimum_stock=minimum_stock,
             category_id=category_id,
             )

         self.repository.save(product)
         return product
