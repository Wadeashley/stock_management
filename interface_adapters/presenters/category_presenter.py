"""
Category Presenter

Formats category data before sending it to the presentation layer.
It ensures a consistent response structure across the application.
"""


class CategoryPresenter:
    @staticmethod
    def present(category):
        return {
            "id": category.category_id,
            "name": category.name,
            "description": category.description,
            }