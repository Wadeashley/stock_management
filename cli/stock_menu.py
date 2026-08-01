"""
Stock Menu

Provides the user interface for stock movement operations.
It allows users to manage inventory movements through
the application controllers.
"""


class StockMenu:

    @staticmethod
    def display():
        print("\n====== STOCK MENU ======")
        print("1. Add Stock")
        print("2. Remove Stock")
        print("3. List Stock Movements")
        print("0. Back")