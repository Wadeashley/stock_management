"""
PostgreSQL Product Repository

Implements the ProductRepository interface using PostgreSQL.
It is responsible for persisting and retrieving product data
from the database.
"""

from interface_adapters.repositories.product_repository import ProductRepository


class PostgreSQLProductRepository(ProductRepository):

    def __init__(self, connection):
        self.connection = connection

    def save(self, product):
        cursor = self.connection.cursor()
        cursor.execute(
            """
            INSERT INTO products
            (product_id, name, description, sku,
            quantity, minimum_stock, category_id)
            VALUES (%s,%s,%s,%s,%s,%s,%s)
            """,
            (
                product.product_id,
                product.name,
                product.description,
                product.sku,
                product.quantity,
                product.minimum_stock,
                product.category_id
                )

        )
        self.connection.commit()
        cursor.close()

    def update(self, product):
        pass

    def delete(self, product_id):
        pass

    def get_by_id(self, product_id):
        pass

    def get_all(self):
        pass
