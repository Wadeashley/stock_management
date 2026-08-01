"""
PostgreSQL Category Repository

Implements the CategoryRepository interface using PostgreSQL.
It handles all persistence operations related to categories.
"""

from interface_adapters.repositories.category_repository import CategoryRepository


class PostgreSQLCategoryRepository(CategoryRepository):

    def __init__(self, connection):
        self.connection = connection

    def save(self, category):
        cursor = self.connection.cursor()

        cursor.execute(
            """
            INSERT INTO categories
            (category_id, name, description)
            VALUES (%s,%s,%s)
            """,
            (
                category.category_id,
                category.name,
                category.description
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
