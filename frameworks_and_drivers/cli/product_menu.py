"""
Product Menu

Provides the user interface for product-related operations.
It interacts with the product controller to execute
the corresponding use cases.
"""


class ProductMenu:

    @staticmethod

    def display():
        print("\n====== PRODUCT MENU ======")
        print("1. Create Product")
        print("2. Update Product")
        print("3. Delete Product")
        print("4. Get Product")
        print("5. List Products")
        print("0. Back")
