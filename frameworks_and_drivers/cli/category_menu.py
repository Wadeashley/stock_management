"""
Category Menu

Provides the user interface for category management.
It forwards user actions to the appropriate controllers.
"""


class CategoryMenu:

    @staticmethod
    def display():
        print("\n====== CATEGORY MENU ======")
        print("1. Create Category")
        print("2. Update Category")
        print("3. Delete Category")
        print("4. Get Category")
        print("5. List Categories")
        print("0. Back")