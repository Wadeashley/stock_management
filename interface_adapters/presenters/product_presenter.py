"""
Product Presenter

Formats product data returned by the use cases.
It prepares the response for the user interface while keeping
presentation concerns separate from business logic.
"""


class ProductPresenter:

    @staticmethod
    def present(product):
        return {
            "id": product.product_id,
            "name": product.name,
            "sku": product.sku,
            "quantity": product.quantity,
            "minimum_stock": product.minimum_stock,
            "category_id": product.category_id,
            }